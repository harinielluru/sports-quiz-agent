import os
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

# Gemini API Key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Chroma Database folder
CHROMA_PATH = "chroma_db"

# Collection name
COLLECTION_NAME = "sports_quiz"

# JSON dataset path
DATA_PATH = "data/sports_facts.json"