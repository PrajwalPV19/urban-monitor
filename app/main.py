from dotenv import load_dotenv
import os
load_dotenv(os.path.join(os.path.dirname(__file__), "..", ".env"), override=True)

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api import routes, websockets

app = FastAPI(
    title="Autonomous Urban Infrastructure Monitor",
    description="AI-powered platform to detect, prioritize, and route urban infrastructure issues.",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(routes.router, prefix="/api/v1")
app.include_router(websockets.router)

@app.get("/")
def read_root():
    return {"message": "Welcome to the Autonomous Urban Infrastructure Monitor API"}
