import io
from fastapi import FastAPI, UploadFile, File, Form, Depends
from pypdf import PdfReader
from analyzer import analyze_resume
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
from models import Analysis
Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()



@app.get("/")
def home():
    return {"message": "Resume-JD Analyzer is running"}


@app.post("/analyze")
async def analyze(resume: UploadFile = File(...), jd_text: str = Form(...), db: Session = Depends(get_db)):
    pdf_bytes = await resume.read()
    reader = PdfReader(io.BytesIO(pdf_bytes))
    resume_text = " ".join((page.extract_text() or "") for page in reader.pages)
    result = analyze_resume(resume_text, jd_text)

    record = Analysis(
        filename=resume.filename,
        jd_text=jd_text,
        match_score=result["match_score"],
        matched_skills=result["matched_skills"],
        missing_skills=result["missing_skills"],
    )
    db.add(record)
    db.commit()
    db.refresh(record)

    return {"id": record.id, "filename": resume.filename, **result}


@app.get("/history")
def history(db: Session = Depends(get_db)):
    rows = db.query(Analysis).order_by(Analysis.id.desc()).limit(20).all()
    return [
        {
            "id": r.id,
            "filename": r.filename,
            "match_score": r.match_score,
            "matched_skills": r.matched_skills,
            "missing_skills": r.missing_skills,
            "created_at": r.created_at,
        }
        for r in rows
    ]