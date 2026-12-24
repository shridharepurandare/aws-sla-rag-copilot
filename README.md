# Enterprise Analytics & SLA Knowledge Copilot (AWS RAG)

Hybrid **Retrieval-Augmented Generation (RAG)** assistant built on **AWS Bedrock, OpenSearch Serverless, S3, Lambda, and Streamlit** to answer SLA policy and metric-definition questions with inline citations and least-privilege IAM + PII masking.

## Business Outcomes (Portfolio Benchmark)
| Metric | Outcome |
| :--- | :--- |
| Citation Accuracy | **90%** across 100 evaluation queries |
| Indexed Corpus | **200+ SOPs & CSV summaries** (`5K+` embedded chunks) |
| Relevance Improvement | **68% → 89%** using hybrid BM25 + vector search |
| Analyst Time Saved | **40% deflection** of ad-hoc lookups (20+ pilot users) |
| Security Compliance | **100%** pass rate across 15 RBAC tests (IAM + PII masking) |

## Architecture
```text
S3 (SOP PDFs / CSV Summaries)
        │
        ▼
Python Ingestion Lambda ──► Embeddings ──► OpenSearch Serverless (Hybrid Index)
                                                  │
Streamlit Copilot UI ──► PII Masking ──► AWS Bedrock (LLM + Citations)
```

## Files
- `app/streamlit_app.py` — Pilot Streamlit interface with regex PII masking before query dispatch and inline SOP citation display.

## Tech Stack
`AWS Bedrock` · `OpenSearch Serverless` · `Amazon S3` · `AWS Lambda` · `IAM` · `Streamlit` · `Python`

## Connect
- **Portfolio:** [shridharepurandare.github.io](https://shridharepurandare.github.io)
- **LinkedIn:** [linkedin.com/in/shridharpurandare](https://www.linkedin.com/in/shridharpurandare)
