from fastapi import FastAPI

app = FastAPI(
    title="FinTrack API",
    description="Finance and budget tracker"
)

@app.get("/")
def root():
    return {"message": "welcome to fintrack"}

@app.get("/health")
def health_check():
    return {"status": "ok"}
