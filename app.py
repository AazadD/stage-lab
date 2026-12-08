import os
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {
        "stage": os.getenv("APP_ENV", "unknown"),
        "version": "v2.0-beta",
        "message": "Initial release"
    }
