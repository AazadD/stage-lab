import os
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {
        "stage": os.getenv("APP_ENV", "unknown"),
        "version": "v1.0",
        "message": "Initial release"
    }
