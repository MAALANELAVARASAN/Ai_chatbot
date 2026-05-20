# AI FAQ Chatbot

Production-ready AI FAQ chatbot built using FastAPI, Streamlit, Sentence Transformers, and semantic similarity search.

The system supports multiple domains including:

- College FAQs
- HR Support
- Customer Support
- Product Assistance

The chatbot uses transformer-based embeddings to understand user intent and retrieve the most semantically relevant response.

---

# Architecture

Frontend:
- Streamlit

Backend:
- FastAPI

AI/NLP:
- Sentence Transformers
- Semantic Embedding Search

---

# System Workflow

User Query
→ Embedding Generation
→ Semantic Similarity Matching
→ FAQ Retrieval
→ Response Generation

---

# Features

- Multi-domain FAQ support
- Transformer-based embeddings
- Semantic search
- FastAPI REST APIs
- Interactive Streamlit UI
- Modular backend architecture
- Lightweight local inference
- Scalable chatbot pipeline

---

# Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| Backend | FastAPI |
| NLP | Sentence Transformers |
| Similarity Search | Scikit-learn |
| Data Processing | Pandas |
| Language | Python |

---

# Embedding Model

Model Used:

all-MiniLM-L6-v2

Purpose:
- Sentence embeddings
- Semantic understanding
- FAQ similarity matching

Advantages:
- Lightweight
- Fast inference
- CPU friendly
- Good semantic accuracy

---

# Project Structure

```text
faq_chatbot/
│
├── backend/
│   ├── main.py
│   ├── embeddings.py
│   ├── retrieval.py
│   ├── response.py
│   └── __init__.py
│
├── frontend/
│   ├── app.py
│   └── .streamlit/
│       └── config.toml
│
├── faq_data/
│   ├── college.csv
│   ├── hr.csv
│   ├── customer.csv
│   └── product.csv
│
├── requirements.txt
├── requirements-dev.txt
├── README.md
└── .gitignore