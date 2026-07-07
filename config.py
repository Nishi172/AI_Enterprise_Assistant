"""
config.py
=========

module contains the configuration for ai enterprise assistant

@author: bhuvadnishigandha@gmail.com
"""

import logging
import os
from pathlib import Path

from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Gemini API Key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY is not set. Please add it to your .env file.")

# Optional Configuration
MODEL_NAME = "gemini-2.5-flash"

# API Configuration
API_TITLE = "AI Enterprise Assistant API"
API_VERSION = "1.0.0"
API_DESCRIPTION = "An AI-powered enterprise assistant built using FastAPI and Gemini."

# =====================================================
# Logging Configuration
# =====================================================

BASE_DIR = Path(__file__).resolve().parent

LOG_DIR = BASE_DIR / "logs"

LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "app.log"

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    handlers=[logging.FileHandler(LOG_FILE, encoding="utf-8"), logging.StreamHandler()],
)

logger = logging.getLogger(__name__)
