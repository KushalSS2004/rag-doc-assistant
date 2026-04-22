import streamlit as st
import tempfile

from utils import load_pdf
from vectorstore import create_vectorstore

from langchain.chains import RetrievalQA
from langchain.llms import HuggingFaceHub
from transformers import pipeline
from langchain_community.llms import HuggingFacePipeline


st.set_page_config(page_title="RAG Document Assistant")
st.title("📄 Smart Document Q&A (RAG System)")

# Upload file
uploaded_file = st.file_uploader("Upload PDF", type="pdf")

if uploaded_file:
    # Save temp file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(uploaded_file.read())
        file_path = tmp.name

    st.success("PDF uploaded successfully!")

    # Process PDF
    docs = load_pdf(file_path)
    vectorstore = create_vectorstore(docs)

    # LLM (you can also use OpenAI if available)
    pipe = pipeline(
    "text2text-generation",
    model="google/flan-t5-base",
    max_length=512
)

    llm = HuggingFacePipeline(pipeline=pipe)

    qa = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=vectorstore.as_retriever()
    )

    query = st.text_input("Ask a question from the document")

    if query:
        response = qa.run(query)
        st.subheader("Answer:")
        st.write(response)