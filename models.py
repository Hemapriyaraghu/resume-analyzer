from database import Base
from sqlalchemy import Column, Integer, String, Float, Text, DateTime, JSON
from datetime import datetime, timezone

class Analysis(Base):
    __tablename__="analyses"
    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String(255))
    jd_text = Column(Text)
    match_score=Column(Float)
    matched_skills=Column(JSON)
    missing_skills=Column(JSON)
    created_at = Column(DateTime,default = lambda: datetime.now(timezone.utc))
 