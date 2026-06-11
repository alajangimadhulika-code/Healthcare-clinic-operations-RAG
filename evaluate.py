import csv
import json
from pathlib import Path

from rag_chatbot import answer_question, tokenize


BASE_DIR = Path(__file__).resolve().parent
EVAL_PATH = BASE_DIR / "data" / "eval_questions.json"
OUTPUT_DIR = BASE_DIR / "outputs"
RESULTS_CSV = OUTPUT_DIR / "evaluation_results.csv"
SUMMARY_JSON = OUTPUT_DIR / "evaluation_summary.json"


def precision_at_k(retrieved_ids: list[str], relevant_ids: set[str], k: int) -> float:
    top_k = retrieved_ids[:k]
    if not top_k:
        return 0.0
    return len(set(top_k) & relevant_ids) / len(top_k)


def recall_at_k(retrieved_ids: list[str], relevant_ids: set[str], k: int) -> float:
    if not relevant_ids:
        return 0.0
    return len(set(retrieved_ids[:k]) & relevant_ids) / len(relevant_ids)


def reciprocal_rank(retrieved_ids: list[str], relevant_ids: set[str]) -> float:
    for index, doc_id in enumerate(retrieved_ids, start=1):
        if doc_id in relevant_ids:
            return 1.0 / index
    return 0.0


def quality_scores(answer: str, retrieved_ids: list[str], relevant_ids: set[str], expected_keywords: list[str]) -> dict:
    answer_tokens = set(tokenize(answer))
    keyword_tokens = {keyword.lower() for keyword in expected_keywords}
    keyword_hits = len(answer_tokens & keyword_tokens)
    keyword_total = max(len(keyword_tokens), 1)

    citation_correctness = 1.0 if set(retrieved_ids[:3]) & relevant_ids else 0.0
    answer_relevance = min(keyword_hits / keyword_total, 1.0)
    completeness = min(keyword_hits / max(keyword_total * 0.7, 1), 1.0)
    faithfulness = 0.0 if "could not find enough information" in answer.lower() else 1.0

    return {
        "answer_relevance": round(answer_relevance, 3),
        "faithfulness": round(faithfulness, 3),
        "citation_correctness": round(citation_correctness, 3),
        "completeness": round(completeness, 3),
    }


def main() -> None:
    questions = json.loads(EVAL_PATH.read_text(encoding="utf-8"))
    OUTPUT_DIR.mkdir(exist_ok=True)
    rows = []

    for item in questions:
        result = answer_question(item["question"], top_k=5)
        retrieved_ids = [item.document.doc_id for item in result["retrieved"]]
        cited_ids = [source["doc_id"] for source in result["sources"]]
        relevant_ids = set(item["relevant_doc_ids"])
        quality = quality_scores(result["answer"], cited_ids, relevant_ids, item["expected_keywords"])

        row = {
            "query_id": item["id"],
            "query": item["question"],
            "expected_relevant_docs": ";".join(item["relevant_doc_ids"]),
            "retrieved_docs": ";".join(retrieved_ids),
            "relevant_retrieved_at_5": len(set(retrieved_ids[:5]) & relevant_ids),
            "precision_at_5": round(precision_at_k(retrieved_ids, relevant_ids, 5), 3),
            "recall_at_5": round(recall_at_k(retrieved_ids, relevant_ids, 5), 3),
            "hit_rate_at_5": 1 if set(retrieved_ids[:5]) & relevant_ids else 0,
            "mrr": round(reciprocal_rank(retrieved_ids, relevant_ids), 3),
            "confidence": result["confidence"],
            "answer": result["answer"],
            **quality,
        }
        rows.append(row)

    fieldnames = list(rows[0].keys())
    with RESULTS_CSV.open("w", encoding="utf-8", newline="") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

    metric_names = [
        "precision_at_5",
        "recall_at_5",
        "hit_rate_at_5",
        "mrr",
        "answer_relevance",
        "faithfulness",
        "citation_correctness",
        "completeness",
    ]
    summary = {
        "question_count": len(rows),
        "averages": {
            metric: round(sum(float(row[metric]) for row in rows) / len(rows), 3)
            for metric in metric_names
        },
    }
    SUMMARY_JSON.write_text(json.dumps(summary, indent=2), encoding="utf-8")

    print(f"Wrote {RESULTS_CSV}")
    print(f"Wrote {SUMMARY_JSON}")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
