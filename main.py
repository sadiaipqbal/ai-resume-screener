"""
AI Resume Screener
--------------------
Reads resumes from a folder, compares each against a job description using
an LLM, and ranks candidates by fit score.

Usage:
    python main.py
"""

from resume_parser import load_all_resumes
from ai_scorer import score_resume
from config import RESUME_FOLDER, SHORTLIST_THRESHOLD

JOB_DESCRIPTION = """We are looking for a Python developer with experience in
building REST APIs, working with SQL databases, and familiarity with cloud
platforms (AWS or Azure). Knowledge of Git and Agile workflows is a plus."""


def run():
    print(f"Loading resumes from '{RESUME_FOLDER}/'...")
    resumes = load_all_resumes(RESUME_FOLDER)

    if not resumes:
        print("No resumes found. Add PDF or TXT files to the resumes folder.")
        return

    results = []
    for filename, text in resumes.items():
        print(f"\nScoring: {filename}")
        result = score_resume(text, JOB_DESCRIPTION)
        result["filename"] = filename
        results.append(result)

    # Sort candidates by score, highest first
    results.sort(key=lambda r: r["score"], reverse=True)

    print("\n" + "=" * 50)
    print("RESULTS")
    print("=" * 50)

    for r in results:
        status = "SHORTLISTED" if r["score"] >= SHORTLIST_THRESHOLD else "Not shortlisted"
        print(f"\n{r['filename']} — Score: {r['score']}/100 [{status}]")
        print(f"  Matched skills: {', '.join(r['matched_skills']) or 'None'}")
        print(f"  Missing skills: {', '.join(r['missing_skills']) or 'None'}")
        print(f"  Summary: {r['summary']}")


if __name__ == "__main__":
    run()
