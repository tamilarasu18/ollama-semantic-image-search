"""
Configuration settings for the image search application.
Get your FREE API keys from:
- Unsplash: https://unsplash.com/developers
- Pexels: https://www.pexels.com/api/
- Pixabay: https://pixabay.com/api/docs/
"""

import os
from dotenv import load_dotenv

load_dotenv()
load_dotenv(".env.local", override=True)

# Ollama settings
OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "gemma3:4b")

# Image API keys (FREE accounts available)
UNSPLASH_ACCESS_KEY = os.getenv("UNSPLASH_ACCESS_KEY", "")
PEXELS_API_KEY = os.getenv("PEXELS_API_KEY", "")
PIXABAY_API_KEY = os.getenv("PIXABAY_API_KEY", "")

# Search settings
MAX_RESULTS_PER_SOURCE = 5
REQUEST_TIMEOUT = 30
