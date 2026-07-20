# 📄 Document Q&A using RAG

A simple Retrieval-Augmented Generation (RAG) application built with **Streamlit** that allows users to upload PDF or TXT documents and ask questions in natural language. The application retrieves the most relevant content from the uploaded document and uses Google's Gemini LLM to generate accurate answers.

---

## 🚀 Features

- Upload PDF or TXT documents
- Extract text from uploaded documents
- Split text into smaller chunks
- Generate embeddings using Hugging Face Sentence Transformers
- Store embeddings in FAISS Vector Database
- Retrieve the most relevant document chunks
- Generate answers using Google Gemini
- Simple and interactive Streamlit UI

---

## 🛠️ Tech Stack

- Python
- Streamlit
- PyPDF
- LangChain
- Hugging Face Embeddings
- Sentence Transformers
- FAISS
- Google Gemini API
- Python Dotenv

---

## 📁 Project Structure

```
StreamLit_RAG_Q&A/
│
├── app.py
├── document_loader.py
├── requirements.txt
├── README.md
├── .env
└── sample.pdf (Optional)
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/document-qa-rag.git
```

```bash
cd document-qa-rag
```

---

### 2. Create a Virtual Environment

Windows

```bash
python -m venv .venv
```

Activate the environment

```bash
.venv\Scripts\activate
```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Create a `.env` file

Create a file named `.env` in the project root.

```env
GOOGLE_API_KEY=YOUR_GOOGLE_API_KEY
```

---

### 5. Run the Application

```bash
streamlit run app.py
```

The application will open automatically in your browser.

---

## 🔄 Application Workflow

```
Upload PDF/TXT
        │
        ▼
Read Document
        │
        ▼
Extract Text
        │
        ▼
Split into Chunks
        │
        ▼
Generate Embeddings
        │
        ▼
Store in FAISS
        │
        ▼
Retrieve Relevant Chunks
        │
        ▼
Generate Answer using Gemini
        │
        ▼
Display Answer
```

---

## 📖 How to Use

1. Launch the Streamlit application.
2. Upload a PDF or TXT document.
3. Wait for the document to be processed.
4. Enter your question in the input box.
5. The application retrieves relevant information from the document and displays the generated answer.

---

## 📦 Requirements

- Python 3.10+
- Streamlit
- PyPDF
- LangChain
- LangChain Community
- LangChain HuggingFace
- LangChain Google GenAI
- Sentence Transformers
- FAISS CPU
- Python Dotenv

---

## 🎯 Future Improvements

- Support DOCX documents
- Chat history
- Multiple document upload
- Persistent FAISS index
- Better UI and chat interface
- Source citation for retrieved answers

---

## 👨‍💻 Author

**Vinod Hampiholi**

Built as part of an AI Internship practice project to understand the Retrieval-Augmented Generation (RAG) pipeline using Streamlit, FAISS, Hugging Face Embeddings, and Google Gemini.
