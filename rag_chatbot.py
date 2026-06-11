import argparse
import math
import re
from collections import Counter, defaultdict
from dataclasses import dataclass
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DOCS_DIR = BASE_DIR / "data" / "source_docs"
DEFAULT_TOP_K = 5
MIN_CONFIDENCE_SCORE = 0.08


STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "can", "for", "from",
    "has", "have", "how", "in", "is", "it", "of", "on", "or", "should",
    "that", "the", "their", "this", "to", "what", "when", "where", "which",
    "who", "with", "within", "will", "about", "into", "than", "then",
}


@dataclass
class Document:
    doc_id: str
    title: str
    path: Path
    text: str
    tokens: list[str]


@dataclass
class RetrievedDocument:
    document: Document
    score: float
    rank: int


def tokenize(text: str) -> list[str]:
    words = re.findall(r"[a-zA-Z0-9]+", text.lower())
    return [word for word in words if word not in STOPWORDS and len(word) > 1]


def sentence_split(text: str) -> list[str]:
    text = re.sub(r"\s+", " ", text.strip())
    return [part.strip() for part in re.split(r"(?<=[.!?])\s+", text) if part.strip()]


def load_documents(docs_dir: Path = DOCS_DIR) -> list[Document]:
    documents = []
    for path in sorted(docs_dir.glob("*.md")):
        text = path.read_text(encoding="utf-8")
        title_match = re.search(r"^#\s+(.+)$", text, flags=re.MULTILINE)
        id_match = re.search(r"^\*\*Document ID:\*\*\s+(.+)$", text, flags=re.MULTILINE)
        title = title_match.group(1).strip() if title_match else path.stem
        doc_id = id_match.group(1).strip() if id_match else path.stem
        documents.append(Document(doc_id=doc_id, title=title, path=path, text=text, tokens=tokenize(text)))
    if not documents:
        raise FileNotFoundError(f"No source documents found in {docs_dir}")
    return documents


class RagIndex:
    def __init__(self, documents: list[Document]):
        self.documents = documents
        self.doc_freq = self._build_doc_freq()
        self.avg_doc_len = sum(len(doc.tokens) for doc in documents) / max(len(documents), 1)

    def _build_doc_freq(self) -> dict[str, int]:
        freq = defaultdict(int)
        for doc in self.documents:
            for token in set(doc.tokens):
                freq[token] += 1
        return dict(freq)

    def _idf(self, token: str) -> float:
        total = len(self.documents)
        freq = self.doc_freq.get(token, 0)
        return math.log((total - freq + 0.5) / (freq + 0.5) + 1.0)

    def _bm25_score(self, query_tokens: list[str], doc: Document) -> float:
        if not query_tokens or not doc.tokens:
            return 0.0
        counts = Counter(doc.tokens)
        k1 = 1.5
        b = 0.75
        score = 0.0
        doc_len = len(doc.tokens)
        for token in query_tokens:
            tf = counts.get(token, 0)
            if tf == 0:
                continue
            numerator = tf * (k1 + 1)
            denominator = tf + k1 * (1 - b + b * doc_len / self.avg_doc_len)
            score += self._idf(token) * numerator / denominator
        return score

    def retrieve(self, query: str, top_k: int = DEFAULT_TOP_K) -> list[RetrievedDocument]:
        query_tokens = tokenize(query)
        scored = [
            RetrievedDocument(document=doc, score=self._bm25_score(query_tokens, doc), rank=0)
            for doc in self.documents
        ]
        scored = [item for item in scored if item.score > 0]
        scored.sort(key=lambda item: item.score, reverse=True)
        for index, item in enumerate(scored[:top_k], start=1):
            item.rank = index
        return scored[:top_k]


def strongest_support(retrieved: list[RetrievedDocument]) -> list[RetrievedDocument]:
    if not retrieved:
        return []
    cutoff = max(MIN_CONFIDENCE_SCORE, retrieved[0].score * 0.75)
    support = [item for item in retrieved if item.score >= cutoff]
    return support or retrieved[:1]


def best_evidence_sentences(query: str, retrieved: list[RetrievedDocument], max_sentences: int = 5) -> list[str]:
    query_tokens = set(tokenize(query))
    candidates = []
    for item in retrieved:
        body = re.sub(r"^#.*?$|^\*\*(Document ID|Domain|Topic Keywords):\*\*.*?$", "", item.document.text, flags=re.MULTILINE)
        for sentence in sentence_split(body):
            lowered = sentence.lower()
            if "this document supports" in lowered or "supervisors should audit" in lowered:
                continue
            sentence_tokens = set(tokenize(sentence))
            overlap = len(query_tokens & sentence_tokens)
            if overlap:
                candidates.append((overlap, item.score, item.document.doc_id, sentence))
    candidates.sort(key=lambda row: (row[0], row[1]), reverse=True)

    selected = []
    seen = set()
    for _, _, doc_id, sentence in candidates:
        normalized = sentence.lower()
        if normalized in seen:
            continue
        selected.append(f"{sentence} [{doc_id}]")
        seen.add(normalized)
        if len(selected) >= max_sentences:
            break
    return selected


def confidence_label(retrieved: list[RetrievedDocument]) -> str:
    if not retrieved:
        return "Low"
    top_score = retrieved[0].score
    if top_score >= 6.0:
        return "High"
    if top_score >= 2.5:
        return "Medium"
    return "Low"


def answer_question(query: str, top_k: int = DEFAULT_TOP_K) -> dict:
    documents = load_documents()
    index = RagIndex(documents)
    retrieved = index.retrieve(query, top_k=top_k)

    if not retrieved or retrieved[0].score < MIN_CONFIDENCE_SCORE:
        return {
            "answer": "I could not find enough information in the provided documents.",
            "sources": [],
            "confidence": "Low",
            "retrieved_context_summary": "No retrieved document had enough lexical overlap with the question.",
            "retrieved": retrieved,
        }

    supporting_retrieval = strongest_support(retrieved)
    evidence = best_evidence_sentences(query, supporting_retrieval)
    if not evidence:
        answer = "I could not find enough information in the provided documents."
    else:
        answer = " ".join(evidence)

    source_docs = []
    seen_ids = set()
    for item in supporting_retrieval:
        if item.document.doc_id in seen_ids:
            continue
        source_docs.append(
            {
                "rank": item.rank,
                "doc_id": item.document.doc_id,
                "title": item.document.title,
                "score": round(item.score, 4),
            }
        )
        seen_ids.add(item.document.doc_id)

    summary = "Top retrieved evidence came from " + ", ".join(
        f"{source['doc_id']} ({source['title']})" for source in source_docs[:3]
    ) + "."

    return {
        "answer": answer,
        "sources": source_docs,
        "confidence": confidence_label(retrieved),
        "retrieved_context_summary": summary,
        "retrieved": retrieved,
        "supporting_retrieval": supporting_retrieval,
    }


def format_response(result: dict) -> str:
    source_lines = ["None"]
    if result["sources"]:
        source_lines = [
            f"{source['rank']}. {source['doc_id']} - {source['title']} (score: {source['score']})"
            for source in result["sources"]
        ]

    return (
        "Answer:\n"
        f"{result['answer']}\n\n"
        "Sources:\n"
        f"{chr(10).join(source_lines)}\n\n"
        "Confidence:\n"
        f"{result['confidence']}\n\n"
        "Retrieved Context Summary:\n"
        f"{result['retrieved_context_summary']}"
    )


def interactive_loop() -> None:
    print("Healthcare RAG Chatbot. Type 'exit' to quit.")
    while True:
        query = input("\nUser question: ").strip()
        if query.lower() in {"exit", "quit"}:
            break
        if not query:
            continue
        print()
        print(format_response(answer_question(query)))


def main() -> None:
    parser = argparse.ArgumentParser(description="Domain-specific RAG chatbot")
    parser.add_argument("question", nargs="*", help="Question to ask the chatbot")
    parser.add_argument("--top-k", type=int, default=DEFAULT_TOP_K, help="Number of documents to retrieve")
    args = parser.parse_args()

    if args.question:
        question = " ".join(args.question)
        print(format_response(answer_question(question, top_k=args.top_k)))
    else:
        interactive_loop()


if __name__ == "__main__":
    main()
