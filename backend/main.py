from fastapi import FastAPI
from backend.routes.leads import router as leads_router

app = FastAPI(
    title="LeadPilot API",
    description="AI-powered B2B lead generation engine",
    version="1.0.0"
)

app.include_router(leads_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to LeadPilot",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
