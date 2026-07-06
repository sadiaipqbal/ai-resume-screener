"""
Uses an LLM to score how well a resume matches a given job description.
"""

import json
from openai import OpenAI
from config import AI_API_KEY

client = OpenAI(api_key=AI_API_KEY)

SYSTEM_PROMPT = """You are an expert technical recruiter. Compare the given resume
against the job description and evaluate the candidate's fit.

Respond ONLY with a valid JSON object in this exact format, no extra text:
{
  "score": <integer 0-100>,
  "matched_skills": [<list of relevant skills found in the resume>],
  "missing_skills": [<list of important skills from the job description not found>],
  "summary": "<one or two sentence summary of the candidate's fit>"
}"""


def score_resume(resume_text: str, job_description: str) -> dict:
    """Send resume + job description to the LLM and get a structured match score."""
    user_prompt = f"""Job Description:
{job_description}

Resume:
{resume_text}"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.2,
        max_tokens=400,
    )

    raw_output = response.choices[0].message.content.strip()

    try:
        return json.loads(raw_output)
    except json.JSONDecodeError:
        return {
            "score": 0,
            "matched_skills": [],
            "missing_skills": [],
            "summary": "Could not parse AI response."
        }
