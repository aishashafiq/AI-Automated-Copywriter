import os
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

# Read API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Gemini model to use
MODEL_NAME = "gemini-2.0-flash"