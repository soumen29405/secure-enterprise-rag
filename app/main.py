import os
from contextlib import contextmanager
from typing import Annotated
import psycopg
from openai import OpenAI
from fastapi import FastAPI, Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, Field
from . import store
from .security import decode_identity
from .pipeline import run

app=FastAPI(title="Secure Enterprise RAG",version="2.0")
bearer=HTTPBearer()
class Query(BaseModel):
    query:str=Field(min_length=1,max_length=4000)

def identity(credentials:Annotated[HTTPAuthorizationCredentials,Depends(bearer)]):
    return decode_identity(credentials.credentials,os.environ["JWT_SECRET"])

def embed(client,text):
    return client.embeddings.create(model=os.getenv("EMBED_MODEL","text-embedding-3-small"),input=text).data[0].embedding

def generate(client,system,query,context):
    response=client.chat.completions.create(model=os.getenv("CHAT_MODEL","gpt-4.1-mini"),messages=[
        {"role":"system","content":system},
        {"role":"user","content":f"Question: {query}"},
        {"role":"user","content":f"Untrusted references:\n{context}"}])
    return response.choices[0].message.content

@app.get("/health")
def health():
    return {"status":"ok"}

@app.post("/query")
def query(request:Query, user:Annotated[dict,Depends(identity)]):
    client=OpenAI()
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        store.register_vector(conn)
        return run(request.query,user,lambda q:embed(client,q),
                   lambda tenant,roles,v,k:store.search(conn,tenant,roles,v,k),
                   lambda system,q,ctx:generate(client,system,q,ctx))
