# 📄 Smart Document Q&A (RAG System)

A **Retrieval-Augmented Generation (RAG)** based AI application that allows users to upload PDF documents and ask questions in natural language. The system retrieves relevant content from the document and generates accurate answers using a Language Model.

---

## 🚀 Features

- 📂 Upload PDF documents
- 🔍 Intelligent document chunking & retrieval
- 🧠 Semantic search using FAISS vector database
- 🤖 Question answering using FLAN-T5 (Hugging Face)
- 💬 Context-aware responses (based only on uploaded document)
- ⚡ Fast inference using embeddings + retrieval pipeline
- 🖥️ Simple Streamlit UI

---

## 🧠 How It Works (RAG Pipeline)

1. **PDF Upload**
   - User uploads a document (PDF)

2. **Text Extraction**
   - PDF is read using `PyPDFLoader`

3. **Chunking**
   - Document is split into smaller text chunks

4. **Embeddings**
   - Text is converted into vector embeddings using `sentence-transformers`

5. **Vector Storage**
   - Embeddings are stored in FAISS index for fast similarity search

6. **Retrieval**
   - User question is matched with most relevant chunks

7. **LLM Generation**
   - Retrieved context + question is sent to FLAN-T5 model
   - Model generates final answer

---

## 🏗️ Tech Stack

- Python 🐍
- Streamlit 🎈
- LangChain 🦜
- FAISS (Vector DB)
- Hugging Face Transformers 🤗
- Sentence Transformers
- PyPDF

---

## 📦 Installation

```bash
# Clone repository
git clone https://github.com/KushalSS2004/rag-doc-assistant.git

cd rag-doc-assistant

# Create virtual environment
python -m venv venv
venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt