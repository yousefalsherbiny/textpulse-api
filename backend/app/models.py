from sqlalchemy import Column, Integer, String, Text, DateTime
from datetime import datetime
from .database import Base

class Document(Base):
    __tablename__ = "documents"

    id = Column(Integer, primary_key=True, index=True)
    filename = Column(String, index=True)
    
    # Status can be: PENDING, PROCESSING, COMPLETED
    status = Column(String, default="PENDING") 
    extracted_text = Column(Text, nullable=True)
    upload_time = Column(DateTime, default=datetime.utcnow)