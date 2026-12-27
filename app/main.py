from typing import Literal
from fastapi import FastAPI
from pydantic import BaseModel, Field
from .pipeline import run
app=FastAPI(title="Secure Enterprise RAG",version="0.1.0")
class Query(BaseModel):
    query:str=Field(min_length=1,max_length=2000)
    role:Literal["employee","security"]
@app.get("/health")
def health():
    return {"status":"ok"}
@app.post("/query")
def query(request:Query):
    return run(request.query,request.role)
