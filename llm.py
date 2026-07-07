"""
llm.py
======

module contains the llm configuration

@author: bhuvadnishigandha@gmail.com
"""

import json
import logging
from pathlib import Path

import google.generativeai as genai

from config import GEMINI_API_KEY, MODEL_NAME, logger

# Gemini configuration
genai.configure(api_key=GEMINI_API_KEY)

model = genai.GenerativeModel(MODEL_NAME)


logger = logging.getLogger(__name__)
PROMPT_PATH = Path("prompts/system_prompt.md")

with open(PROMPT_PATH, "r", encoding="utf-8") as f:
    SYSTEM_PROMPT = f.read()


def ask_llm(question: str):
    """
    Sends the user's question to Gemini and returns parsed JSON.
    """

    prompt = f"""
{SYSTEM_PROMPT}

User Question:
{question}
"""
    logger.info("Sending prompt to Gemini.")
    response = model.generate_content(prompt)

    text = response.text.strip()

    # Remove markdown if Gemini returns ```json
    text = text.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(text)
    except Exception:
        logger.error("Error while parsing Gemini response.")
        return {
            "intent": "general_question",
            "employee_id": "",
            "issue": "",
            "response": text,
        }
