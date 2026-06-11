# Module 6: Domain-Specific RAG Chatbot

This project builds a domain-specific Retrieval-Augmented Generation chatbot for a healthcare policy and clinical operations knowledge base.

The chatbot uses 50 local source documents, retrieves the most relevant passages for a question, generates a grounded answer, cites sources, and evaluates retrieval accuracy plus answer quality.

## Domain

Healthcare clinic operations, including diabetes care, hypertension care, asthma protocols, infection control, medication safety, telehealth, patient privacy, laboratory workflows, emergency triage, and chronic kidney disease.

## Project Structure

```text
.
├── data/
│   ├── source_docs/          # 50 domain-specific source documents
│   └── eval_questions.json   # Evaluation questions with expected source documents
├── outputs/
│   ├── evaluation_results.csv
│   └── evaluation_summary.json
├── scripts/
│   └── generate_documents.py # Rebuilds the 50 source documents
├── rag_chatbot.py            # CLI chatbot and retrieval pipeline
├── evaluate.py               # Retrieval and answer quality evaluation
└── report.md                 # Final project report
```

## Setup

No external Python packages are required.

Use Python 3.10 or newer:

```powershell
python --version
```

## Rebuild Source Documents

The repository already includes the generated documents. To regenerate them:

```powershell
python scripts/generate_documents.py
```

## Run the Chatbot

Ask one question:

```powershell
python rag_chatbot.py "What follow-up is recommended for adults with type 2 diabetes?"
```

Start interactive mode:

```powershell
python rag_chatbot.py
```

Type `exit` to quit.

## Run the Local Web App

```powershell
python web_app.py
```

Open:

```text
http://127.0.0.1:8000
```

## Run with Streamlit

Install Streamlit:

```powershell
pip install -r requirements.txt
```

Start the Streamlit app:

```powershell
streamlit run streamlit_app.py
```

Streamlit usually opens:

```text
http://localhost:8501
```

## Deploy on Streamlit Community Cloud

1. Push this project to a GitHub repository.
2. Go to `https://share.streamlit.io`.
3. Sign in with GitHub.
4. Click `New app`.
5. Select your repository, branch, and main file:

```text
streamlit_app.py
```

6. Click `Deploy`.

The deployed app will install packages from `requirements.txt` and use the included `data/source_docs` folder.

## Run Evaluation

```powershell
python evaluate.py
```

Evaluation outputs are written to:

```text
outputs/evaluation_results.csv
outputs/evaluation_summary.json
```

## Output Format

```text
Answer:
<grounded answer from retrieved context>

Sources:
1. <document id and title>
2. <document id and title>

Confidence:
<High / Medium / Low>

Retrieved Context Summary:
<short evidence summary>
```

## Evaluation Metrics

- Precision@5
- Recall@5
- Hit Rate@5
- Mean Reciprocal Rank
- Answer relevance
- Faithfulness
- Citation correctness
- Completeness

## Constraint Handling

If the system cannot find enough supporting context, it returns:

```text
I could not find enough information in the provided documents.
```
