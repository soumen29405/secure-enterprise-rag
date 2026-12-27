import time,jwt,pytest
from fastapi import HTTPException
from app.security import decode_identity
def test_valid():
    secret="test-secret-01234567890123456789012345678901"
    token=jwt.encode(dict(sub="u",tenant="t",roles=["employee"],iss="rag-auth",aud="rag-api",exp=time.time()+60),secret,algorithm="HS256")
    assert decode_identity(token,secret)["tenant"]=="t"
def test_invalid():
    with pytest.raises(HTTPException): decode_identity("bad","test-secret-01234567890123456789012345678901")
