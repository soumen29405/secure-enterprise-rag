import json,os,sys
import psycopg
from openai import OpenAI
from .store import init,upsert
from .main import embed

def ingest(path):
    client=OpenAI()
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        init(conn)
        with open(path,encoding="utf-8") as f:
            for line in f:
                d=json.loads(line)
                if not all(isinstance(d[k],str) and d[k] for k in ("tenant","id","text")) or not isinstance(d["roles"],list) or not d["roles"] or not all(isinstance(x,str) for x in d["roles"]):
                    raise ValueError("Invalid document")
                upsert(conn,d["tenant"],d["id"],d["text"],d["roles"],embed(client,d["text"]))
if __name__=="__main__":
    ingest(sys.argv[1])
