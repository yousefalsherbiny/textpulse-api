import asyncio
import json
import os
import redis.asyncio as aioredis
from fastapi import FastAPI, Depends, UploadFile, File, HTTPException, WebSocket, WebSocketDisconnect
from sqlalchemy.orm import Session
from typing import List
from . import models, database
from .tasks import process_document_task

models.Base.metadata.create_all(bind=database.engine)

app = FastAPI(title="TextPulse API", version="1.0.0")

REDIS_URL = os.getenv("REDIS_URL", "redis://cache:6379/0")

# --- WebSocket Manager ---
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            await connection.send_text(message)

manager = ConnectionManager()

# Background task to listen for Redis messages
async def redis_listener():
    redis_client = aioredis.from_url(REDIS_URL)
    pubsub = redis_client.pubsub()
    await pubsub.subscribe("notifications_channel")
    
    while True:
        try:
            message = await pubsub.get_message(ignore_subscribe_messages=True)
            if message:
                data = json.loads(message["data"].decode("utf-8"))
                ws_msg = f"Real-Time Alert: Document {data['document_id']} is now {data['status']}!"
                await manager.broadcast(ws_msg)
            await asyncio.sleep(0.1)
        except Exception as e:
            print(f"Redis listener error: {e}")

@app.on_event("startup")
async def startup_event():
    asyncio.create_task(redis_listener())

@app.get("/")
async def root():
    return {"status": "ok", "message": "TextPulse API is running!"}

@app.post("/upload/")
async def upload_document(file: UploadFile = File(...), db: Session = Depends(database.get_db)):
    new_doc = models.Document(filename=file.filename, status="PENDING")
    db.add(new_doc)
    db.commit()
    db.refresh(new_doc)
    process_document_task.delay(new_doc.id)
    return {"message": "File uploaded, processing started", "document_id": new_doc.id}

@app.websocket("/ws/notifications")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)