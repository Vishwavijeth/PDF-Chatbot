import os
from dotenv import load_dotenv

load_dotenv()

class Settings:
    HF_API_TOKEN = os.getenv("HF_API_TOKEN")
    EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
    LLM_REPO_ID = "google/flan-t5-base"

settings = Settings()
