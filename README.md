# Smart Document Q&A (RAG System)

## Project Overview

The Smart Document Q&A System is a **Retrieval-Augmented Generation (RAG)** application that enables users to upload PDF documents and ask questions in natural language. The system retrieves relevant information from the uploaded document using semantic search and generates accurate, context-aware responses with a Large Language Model (LLM).

---

## Features

* Upload and process PDF documents
* Automatic text extraction and document chunking
* Semantic search using the FAISS vector database
* Context-aware question answering
* Retrieval-Augmented Generation (RAG) pipeline
* Interactive web interface built with Streamlit
* Fast and efficient document retrieval

---

## System Architecture

The application follows a Retrieval-Augmented Generation (RAG) workflow:

1. **Document Upload**

   * The user uploads a PDF document.

2. **Text Extraction**

   * Text is extracted from the PDF using `PyPDFLoader`.

3. **Document Chunking**

   * The extracted text is divided into smaller chunks for efficient retrieval.

4. **Embedding Generation**

   * Text chunks are converted into vector embeddings using Sentence Transformers.

5. **Vector Storage**

   * Embeddings are stored in a FAISS vector database for similarity search.

6. **Context Retrieval**

   * Relevant document chunks are retrieved based on the user's query.

7. **Answer Generation**

   * The retrieved context and user query are passed to the FLAN-T5 model to generate the final response.

---

## Technology Stack

| Category             | Technologies          |
| -------------------- | --------------------- |
| Programming Language | Python                |
| Web Framework        | Streamlit             |
| LLM Framework        | LangChain             |
| Vector Database      | FAISS                 |
| Language Model       | Hugging Face FLAN-T5  |
| Embedding Model      | Sentence Transformers |
| Document Processing  | PyPDFLoader           |
| Machine Learning     | Transformers          |

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/KushalSS2004/rag-doc-assistant.git
cd rag-doc-assistant
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows**

```bash
venv\Scripts\activate
```

**Linux/macOS**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Application

Start the Streamlit application using:

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

---

## Project Structure

```text
rag-doc-assistant/
│
├── app.py                  # Streamlit application
├── requirements.txt        # Project dependencies
├── vector_store/           # FAISS index
├── uploads/                # Uploaded PDF files
├── utils.py                # Helper functions
├── embeddings.py           # Embedding generation
├── retrieval.py            # Retrieval pipeline
├── llm.py                  # FLAN-T5 model integration
└── README.md
```

---

## Future Enhancements

* Support multiple document uploads
* Add chat history and conversational memory
* Integrate cloud-based LLMs such as GPT or Gemini
* Support additional document formats (DOCX, TXT, PPT)
* Deploy the application using Docker and AWS
* Improve retrieval accuracy with hybrid search

---

## License

This project is licensed under the MIT License.

---

## Author

**Kushal Shiddibhavi**

GitHub: https://github.com/KushalSS2004
