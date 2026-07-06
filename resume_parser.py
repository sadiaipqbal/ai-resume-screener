"""
Extracts raw text from resume files (PDF or plain text).
"""

import os
from pypdf import PdfReader


def extract_text_from_pdf(filepath: str) -> str:
    """Read all text content from a PDF resume."""
    reader = PdfReader(filepath)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text.strip()


def extract_text_from_txt(filepath: str) -> str:
    """Read content from a plain text resume."""
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        return f.read().strip()


def extract_resume_text(filepath: str) -> str:
    """Detect file type and extract text accordingly."""
    if filepath.lower().endswith(".pdf"):
        return extract_text_from_pdf(filepath)
    elif filepath.lower().endswith(".txt"):
        return extract_text_from_txt(filepath)
    else:
        raise ValueError(f"Unsupported file type: {filepath}")


def load_all_resumes(folder: str) -> dict:
    """
    Load and extract text from every resume in the given folder.
    Returns a dict: {filename: extracted_text}
    """
    resumes = {}
    for filename in os.listdir(folder):
        filepath = os.path.join(folder, filename)
        if os.path.isfile(filepath):
            try:
                resumes[filename] = extract_resume_text(filepath)
            except ValueError:
                continue  # skip unsupported file types
    return resumes
