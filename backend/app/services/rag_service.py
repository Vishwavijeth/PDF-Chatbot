from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_huggingface import HuggingFaceEndpoint
from langchain_classic.chains import RetrievalQA
from app.core.config import settings
import os

# Global variable to store the vector store in memory for simplicity
vector_store = None

def get_embeddings():
    return HuggingFaceEmbeddings(model_name=settings.EMBEDDING_MODEL)

def create_vector_store(chunks):
    global vector_store
    embeddings = get_embeddings()
    vector_store = FAISS.from_documents(chunks, embeddings)
    return vector_store

from langchain_huggingface import HuggingFacePipeline

def get_llm():
    # Use local pipeline to avoid API issues
    return HuggingFacePipeline.from_model_id(
        model_id=settings.LLM_REPO_ID,
        task="text2text-generation",
        pipeline_kwargs={"max_new_tokens": 512},
    )

def get_answer(query):
    global vector_store
    if not vector_store:
        return "Please upload a PDF first."
    
    llm = get_llm()
    retriever = vector_store.as_retriever()
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        return_source_documents=True
    )
    
    result = qa_chain.invoke({"query": query})
    return result
