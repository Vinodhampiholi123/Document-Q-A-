import os
import streamlit as st
from dotenv import load_dotenv

from document_loader import load_pdf, load_txt

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI

try:
    from langchain_classic.chains import RetrievalQA
except (ImportError, ModuleNotFoundError):
    
    from langchain.chains import RetrievalQA # pyright: ignore[reportMissingImports]


# Load environment variables
load_dotenv(override=True)

# Streamlit Page Config
st.set_page_config(page_title="Document Q&A using RAG", layout="centered")

st.title("📄 Document Q&A using RAG")


# Helper Functions
def split_text(text: str, chunk_size: int = 500, chunk_overlap: int = 50):
    splitter = RecursiveCharacterTextSplitter(chunk_size=chunk_size, chunk_overlap=chunk_overlap)
    return splitter.split_text(text)


@st.cache_resource
def get_embedding_model():
    return HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"}
    )


def create_vector_store(chunks, embedding_model):
    return FAISS.from_texts(chunks, embedding_model)


def load_llm(model_name: str = "llama-3.3-70b-versatile"):
    key = os.getenv("GROQ_API_KEY")
    if not key:
        raise ValueError("GROQ_API_KEY is missing. Please set it in your .env file.")
    return ChatOpenAI(
        openai_api_key=key,
        openai_api_base="https://api.groq.com/openai/v1",
        model_name=model_name,
        temperature=0,
        max_retries=3,
    )


def create_rag_chain(llm, retriever):
    return RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        chain_type="stuff"
    )


@st.cache_resource(show_spinner="Processing document & building vector store...")
def process_document(file_name, file_bytes):
    with open(file_name, "wb") as f:
        f.write(file_bytes)

    if file_name.endswith(".pdf"):
        text = load_pdf(file_name)
    else:
        text = load_txt(file_name)

    chunks = split_text(text)
    embedding_model = get_embedding_model()
    vector_store = create_vector_store(chunks, embedding_model)
    return vector_store


# File Upload & Q&A
uploaded_file = st.file_uploader(
    "Upload a PDF or TXT file",
    type=["pdf", "txt"]
)

if uploaded_file is not None:
    vector_store = process_document(uploaded_file.name, uploaded_file.getvalue())
    retriever = vector_store.as_retriever(search_kwargs={"k": 3})

    st.success("Document ready! Powered by **Groq (llama-3.3-70b-versatile)**")

    # Form to submit questions
    with st.form("qa_form"):
        question = st.text_input("Ask a question about the document")
        submit_button = st.form_submit_button("Ask Question")

    if submit_button and question:
        with st.spinner("Querying Groq..."):
            try:
                llm = load_llm()
                qa_chain = create_rag_chain(llm, retriever)
                result = qa_chain.invoke({"query": question})

                st.subheader("Answer")
                st.write(result["result"])

            except Exception as e:
                st.error(f"Error: {e}")