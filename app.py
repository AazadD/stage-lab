import os
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {
        "stage": os.getenv("APP_ENV", "unknown"),
        "version": "v3.0-runner-test",
        "message": "Initial release"
    }
