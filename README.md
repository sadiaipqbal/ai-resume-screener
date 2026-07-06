# AI Resume Screener

An AI-powered tool that automatically screens and ranks resumes against a job description using an LLM (OpenAI GPT), helping recruiters shortlist the best-fit candidates faster.

## Features
- Extracts text from PDF or plain text resumes
- Uses an LLM to compare each resume against a job description
- Scores candidates from 0-100 based on fit
- Lists matched and missing skills for each candidate
- Automatically ranks and shortlists candidates above a configurable threshold

## Tech Stack
- Python 3
- OpenAI API (LLM for resume evaluation)
- pypdf (PDF text extraction)
- python-dotenv (environment variable management)

## Project Structure
```
ai-resume-screener/
│── main.py                      # Entry point — runs the full screening pipeline
│── resume_parser.py              # Extracts text from PDF/TXT resumes
│── ai_scorer.py                   # Scores resumes against the job description using the LLM
│── config.py                       # Loads settings from environment variables
│── requirements.txt                 # Python dependencies
│── env.example                       # Example environment configuration
│── resumes/                           # Folder to place candidate resumes
```

## How It Works
1. `resume_parser.py` reads every resume file in the `resumes/` folder and extracts its text.
2. Each resume's text is sent to `ai_scorer.py` along with the job description.
3. The LLM returns a structured score (0-100), matched skills, missing skills, and a short summary.
4. `main.py` ranks all candidates by score and marks those above the shortlist threshold.

## Setup

1. Clone the repository:
```bash
git clone https://github.com/sadiaipqbal/ai-resume-screener.git
cd ai-resume-screener
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Copy `env.example` to `.env` and add your API key:
```bash
cp env.example .env
```

4. Add resumes (PDF or TXT) to the `resumes/` folder.

5. (Optional) Edit the `JOB_DESCRIPTION` variable in `main.py` to match the role you're hiring for.

6. Run the script:
```bash
python main.py
```

## Example Output
```
resume_john.pdf — Score: 82/100 [SHORTLISTED]
  Matched skills: Python, REST APIs, SQL, Git
  Missing skills: AWS
  Summary: Strong backend developer with solid API and database experience.
```

## Future Improvements
- Build a web interface for uploading resumes and viewing results
- Support batch comparison against multiple job openings
- Export results to CSV or Excel
- Add resume-to-interview-question generation

## Disclaimer
This project is for educational and portfolio purposes. AI-generated scores should support, not replace, human judgment in real hiring decisions.
