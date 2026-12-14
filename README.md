# Resume-JD Analyzer API

A FastAPI project that compares a resume (PDF) with a job description and returns a
match score, the skills that match, and the skills that are missing. Every analysis
is saved in PostgreSQL so past results can be retrieved later.

## Features
- Upload a resume as a PDF and paste a job description
- Text extraction from the PDF using pypdf
- Skill extraction from both texts using a keyword list with word-boundary regex matching
- Match score = 60% skill coverage + 40% TF-IDF text similarity (scikit-learn)
- Saves every analysis in PostgreSQL (hosted on Neon) using SQLAlchemy
- `GET /history` returns the 20 most recent saved analyses
- Interactive API docs at `/docs` (Swagger UI)

## Tech stack
Python, FastAPI, PostgreSQL (Neon), SQLAlchemy, scikit-learn, pypdf, Uvicorn, Git

## How to run
```bash
git clone https://github.com/Hemapriyaraghu/resume-analyzer.git
cd resume-analyzer
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
```
Create a free PostgreSQL database (for example on neon.tech) and add a `.env` file in the
project folder:
```
DATABASE_URL=postgresql://user:password@host/dbname?sslmode=require
```
The `.env` file is not in the repo. The `analyses` table is created automatically on first run.

```bash
python -m uvicorn main:app --reload
```
Open http://127.0.0.1:8000/docs, try `POST /analyze`, upload a PDF resume and paste a job description.

## Endpoints
- `GET /` health check
- `POST /analyze` upload a PDF resume and a job description; returns the score and skills, and saves the result
- `GET /history` returns the 20 most recent saved analyses

## Example response
```json
{
  "id": 1,
  "filename": "resume.pdf",
  "match_score": 32.2,
  "matched_skills": ["python"],
  "missing_skills": ["java"]
}
```

## Limitations
- Only finds skills listed in `skills.py` (keyword matching, no understanding of meaning)
- Scanned (image-only) PDFs are not supported
- No authentication yet, so `/history` is shared by all users

## Planned
- [x] Save analysis history in PostgreSQL
- [ ] LLM-based analysis alongside the rule-based score
- [ ] Tests with pytest
- [ ] Deployment
- [ ] Simple frontend

## Author
Hemapriya R