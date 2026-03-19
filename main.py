from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/")
def hello():
    return {"message": "Hello Akshay 🚀 from Cloud Run"}

@app.get("/health")
def health():
    return {"status": "ok"}