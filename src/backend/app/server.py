from fastapi import Depends, HTTPException, status
from typing import Annotated
from fastapi import Header
from fastapi.security import APIKeyHeader
from fastapi import HTTPException, status
from fastapi import FastAPI, Request
from chainlit.utils import mount_chainlit
import os


# Check that there's an API key for Gemini, else raise an error
if not os.getenv("GEMINI_API_KEY"):
    raise ValueError("GEMINI_API_KEY is not set, get one at https://ai.google.dev/")

app = FastAPI()

mount_chainlit(app=app, target="chainlit_app.py", path="/chainlit")

if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
