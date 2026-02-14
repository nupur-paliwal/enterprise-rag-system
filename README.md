# Enterprise Document Q&A System (RAG)

Built using:

- LangChain
- Ollama (phi3:mini)
- FAISS vector database
- FastAPI backend
- Streamlit frontend

Features:

- Retrieval Augmented Generation (RAG)
- Streaming responses
- REST API
- Local LLM (no paid APIs)
- Semantic document search

Run:

uvicorn app.main:app --reload

streamlit run streamlit_app.py
