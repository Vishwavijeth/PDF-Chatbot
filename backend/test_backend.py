import os
from dotenv import load_dotenv
from app.services.rag_service import create_vector_store, get_answer
from langchain_core.documents import Document

# Load env vars
load_dotenv()

def test_rag():
    print("Testing RAG Service...")
    
    # Mock documents
    chunks = [
        Document(page_content="The capital of France is Paris.", metadata={"source": "test"}),
        Document(page_content="The capital of Spain is Madrid.", metadata={"source": "test"}),
    ]
    
    print("Creating vector store...")
    try:
        create_vector_store(chunks)
        print("Vector store created.")
    except Exception as e:
        print(f"Error creating vector store: {e}")
        return

    print("Querying LLM...")
    try:
        response = get_answer("What is the capital of France?")
        print(f"Response: {response}")
    except Exception as e:
        print(f"Error querying LLM: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_rag()
