"""
Configuration settings for the AI Resume Screener.
"""

import os
from dotenv import load_dotenv

load_dotenv()

# AI API key (OpenAI used here for scoring/matching)
AI_API_KEY = os.getenv("AI_API_KEY")

# Folder where resume PDFs/text files are stored
RESUME_FOLDER = os.getenv("RESUME_FOLDER", "resumes")

# Minimum score (0-100) to shortlist a candidate
SHORTLIST_THRESHOLD = int(os.getenv("SHORTLIST_THRESHOLD", 70))
