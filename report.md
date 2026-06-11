# Module 6 Final Report

## Project Summary

This project implements a domain-specific RAG chatbot for healthcare clinic operations. The knowledge base contains 50 source documents covering ten operational and clinical topics. The chatbot retrieves relevant documents with a BM25-style lexical retriever and generates extractive, source-cited answers from the retrieved context.

## Role / Persona

The chatbot acts as a healthcare clinic operations assistant. It answers questions for staff using only the local source documents and includes citations for the retrieved evidence.

## Input Data

- 50 Markdown source documents
- Domain: healthcare clinic operations
- Topics: diabetes, hypertension, asthma, infection control, medication safety, telehealth, privacy, laboratory workflow, emergency triage, and chronic kidney disease

## Pipeline

1. Load source documents from `data/source_docs`.
2. Tokenize and normalize document text.
3. Build document-frequency statistics.
4. Retrieve top-k documents using BM25-style scoring.
5. Extract the strongest evidence sentences.
6. Generate an answer with document citations.
7. Report confidence and retrieved context summary.
8. Evaluate using 10 labeled questions.

## Output Format

Each response includes:

- Answer
- Sources
- Confidence
- Retrieved Context Summary

## Evaluation Method

Retrieval accuracy is measured using Precision@5, Recall@5, Hit Rate@5, and Mean Reciprocal Rank. Answer quality is estimated with relevance, faithfulness, citation correctness, and completeness heuristics.

## Evaluation Results

The included evaluation set contains 10 labeled domain questions. The latest run produced:

| Metric | Score |
|---|---:|
| Precision@5 | 0.520 |
| Recall@5 | 0.867 |
| Hit Rate@5 | 1.000 |
| Mean Reciprocal Rank | 0.883 |
| Answer Relevance | 0.950 |
| Faithfulness | 1.000 |
| Citation Correctness | 1.000 |
| Completeness | 0.995 |

## Constraints

- The system uses at least 50 source documents.
- Answers are grounded in retrieved context.
- Sources are shown for every answer with supporting retrieval.
- If support is missing, the chatbot says it could not find enough information.
- No external API or internet access is required.

## Observations

The system works well for direct policy questions where query terms overlap with source documents. It is intentionally transparent and easy to run in an academic environment. The main limitation is that lexical retrieval is less effective for questions using synonyms that do not appear in the documents. A production version could add embeddings, semantic reranking, and an LLM-based evaluator.
