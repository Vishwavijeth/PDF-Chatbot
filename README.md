# PDF-Chatbot

A chatbot that can answer questions from uploaded PDF documents using semantic search and vector embeddings.

---

## Tech Stack

- **Backend:** Python, FastAPI  
- **Frontend:** React.js, JavaScript  
- **Libraries / Tools:** LangChain, Hugging Face, Vector Database  

---

## Features / Implementation

1. **PDF Upload:** Users can upload PDF documents through the web interface.  
2. **Text Extraction:** Extracts text from the uploaded PDF.  
3. **Text Chunking:** Splits extracted text into manageable chunks.  
4. **Embeddings Creation:** Converts each chunk into embeddings (vector representations).  
5. **Vector Database:** Stores embeddings for semantic search.  
6. **Semantic Search:** Finds the most relevant chunks based on the user query.  
7. **Answer Generation:** Generates answers using the retrieved chunks.  
8. **Display Answer:** Shows the answer to the user on the frontend.  

---

## Setup

### Backend

1. Navigate to the backend folder:  
   ```bash
   cd backend
2. Create a virtual environment:
    ```bash
   python -m venv myvenv
   source myvenv/bin/activate
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
4. Run the FastAPI server:
   ```bash
   uvicorn main:app --reload

### Fontend

1. Navigate to the frontend folder:
   ```bash
   cd frontend
2. Install dependencies
   ```bash
   npm install
3. Start the development server:
   ```bash
   npm run dev


