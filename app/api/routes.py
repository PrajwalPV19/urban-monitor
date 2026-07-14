from fastapi import APIRouter, UploadFile, File, BackgroundTasks
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
import os
import shutil
import asyncio

from app.services.vision import process_image
from app.services.agent import evaluate_issue_with_groq
from app.services.aws import upload_to_s3
from app.api.websockets import manager

router = APIRouter()

class IssueReport(BaseModel):
    id: str
    type: str
    severity: str
    location: dict
    timestamp: str

def handle_image_processing(file_path: str, filename: str):
    # 1. Vision Processing
    vision_results = process_image(file_path)
    
    if vision_results.get("status") == "success":
        # 2. Agent Evaluation
        agent_results = evaluate_issue_with_groq(vision_results)
        
        # 3. AWS Upload (Upload processed image if available)
        processed_path = vision_results.get("processed_image_path")
        if processed_path and os.path.exists(processed_path):
            upload_to_s3(processed_path, f"processed_{filename}")
            
        # 4. Notify via WebSocket
        import json
        notification = {
            "event": "processing_complete",
            "filename": filename,
            "vision": vision_results.get("detections"),
            "agent": agent_results
        }
        # In a real app we would use an event loop, but for sync context:
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        loop.run_until_complete(manager.broadcast(json.dumps(notification)))
        loop.close()

@router.post("/upload")
async def upload_image(background_tasks: BackgroundTasks, file: UploadFile = File(...)):
    os.makedirs("data/uploads", exist_ok=True)
    file_path = f"data/uploads/{file.filename}"
    
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    background_tasks.add_task(handle_image_processing, file_path, file.filename)
    
    return {"message": "Image uploaded successfully for processing", "filename": file.filename}

@router.get("/issues", response_model=List[IssueReport])
def get_issues():
    return [
        {
            "id": "1",
            "type": "pothole",
            "severity": "high",
            "location": {"lat": 40.7128, "lng": -74.0060},
            "timestamp": datetime.now().isoformat()
        }
    ]
