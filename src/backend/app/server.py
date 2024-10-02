from fastapi import Depends, HTTPException, status
from typing import Annotated
from fastapi import Header
from fastapi.security import APIKeyHeader
from fastapi import HTTPException, status
from fastapi import FastAPI, Request


app = FastAPI()


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
