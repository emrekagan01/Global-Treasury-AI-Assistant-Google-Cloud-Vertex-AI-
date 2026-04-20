# Global Treasury AI Assistant & Analytics 🏦

This project is an enterprise-grade AI assistant built on **Google Cloud Vertex AI**, specifically designed for modern finance teams and CFOs. It operates on a "Zero Hallucination" principle to safely assist with liquidity management and risk compliance.

## ✨ Key Features
- **Strict RAG Architecture:** The Gemini models are constrained to answer based *only* on provided corporate documents (PDF/Policy).
- **BigQuery Integration:** Foundation for querying regional bank balances and structured financial data.
- **AI-Driven Automation:** Utilizes n8n to automatically ingest incoming financial documents into Cloud Storage.

## 🛠 Tech Stack
- **Google Cloud Platform (GCP):** Vertex AI, BigQuery, Cloud Storage.
- **n8n:** Workflow automation.
- **Python:** API integration.

## 📊 Architecture
1. **Ingestion:** Bank data -> BigQuery, Policies -> Cloud Storage.
2. **Indexing:** Vertex AI Search creates a vectorized Data Store.
3. **Querying:** User asks questions via Natural Language.
4. **Response:** Gemini extracts precise answers with citations.