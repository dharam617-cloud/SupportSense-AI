from fastapi import FastAPI

app = FastAPI(
    title="SupportSense AI API",
    description="Enterprise IT Support Resolution Agent for ApexIT Solutions",
    version="1.0.0"
)

@app.get("/")
def root():
    return {
        "message": "Welcome to SupportSense AI",
        "company": "ApexIT Solutions",
        "status": "Running"
    }

@app.get("/health")
def health():
    return {
        "status": "Healthy"
    }