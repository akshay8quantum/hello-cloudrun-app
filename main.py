from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def hello():
    return {"message": "Hello from Cloud Run"}

@app.get("/health")
def health():
    return {"status": "ok"}
