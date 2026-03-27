from fastapi import FastAPI, Depends, HTTPException
from app.api import endpoints

app = FastAPI(
    title="360Magicians Magiciancore Controller",
    description="Deaf-first AI Business Ecosystem Orchestrator",
    version="0.1.0",
)

# Include API endpoints
app.include_router(endpoints.router, prefix="/api/v1")

@app.get("/")
async def root():
    return {"message": "Welcome to Magiciancore Controller (Deaf-first AI Ecosystem)"}

@app.get("/health")
async def health_check():
    return {"status": "healthy"}
