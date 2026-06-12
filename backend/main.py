from fastapi import FastAPI

app = FastAPI(
    title="AI Personal OS",
    version="0.1.0",
)

@app.get("/")
def read_root():
    return {"message": "AI Personal OS backend is running"}

@app.get("/health")
def health_check():
    return {"status": "ok"}