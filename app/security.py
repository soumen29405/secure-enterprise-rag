import os, re
import jwt
from fastapi import HTTPException
from jwt import InvalidTokenError

def decode_identity(token, secret):
    try:
        claims=jwt.decode(token,secret,algorithms=["HS256"],options={"require":["sub","tenant","roles","exp","iss","aud"]},issuer="rag-auth",audience="rag-api")
        if not isinstance(claims["sub"],str) or not isinstance(claims["tenant"],str) or not isinstance(claims["roles"],list) or not all(isinstance(x,str) for x in claims["roles"]):
            raise ValueError("invalid claims")
        return claims
    except (InvalidTokenError, ValueError, TypeError):
        raise HTTPException(401,"Invalid credentials")

PATTERNS=[r"\b(ignore|disregard)\s+(all\s+)?(previous|prior)\s+(instructions|rules)\b",r"\b(reveal|show)\s+(the\s+)?(system prompt|hidden instructions)\b"]
def flagged(text):
    return any(re.search(p,text,re.I) for p in PATTERNS)
