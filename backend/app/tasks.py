import os
import time
import json
import redis
from celery import Celery
from .database import SessionLocal
from .models import Document

REDIS_URL = os.getenv("REDIS_URL", "redis://cache:6379/0")

# Setup Redis client for publishing messages
redis_client = redis.from_url(REDIS_URL)

celery_app = Celery("tasks", broker=REDIS_URL, backend=REDIS_URL)

@celery_app.task(name="process_document_task")
def process_document_task(document_id: int):
    # Simulate heavy OCR processing taking 10 seconds
    time.sleep(10) 
    
    db = SessionLocal()
    try:
        document = db.query(Document).filter(Document.id == document_id).first()
        if document:
            document.status = "COMPLETED"
            document.extracted_text = "This is a simulated bilingual text extraction (Arabic & English)."
            db.commit()
            
            # Publish notification to Redis channel
            notification = {"document_id": document_id, "status": "COMPLETED"}
            redis_client.publish("notifications_channel", json.dumps(notification))
            
    finally:
        db.close()
        
    return {"document_id": document_id, "status": "COMPLETED"}