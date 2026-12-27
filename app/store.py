from pgvector.psycopg import register_vector
from pgvector import Vector
from psycopg.types.json import Jsonb

SCHEMA = """
CREATE EXTENSION IF NOT EXISTS vector;
CREATE TABLE IF NOT EXISTS rag_chunks (
 tenant text NOT NULL, id text NOT NULL, body text NOT NULL,
 roles text[] NOT NULL, embedding vector(1536) NOT NULL,
 PRIMARY KEY (tenant,id));
CREATE INDEX IF NOT EXISTS rag_tenant_idx ON rag_chunks(tenant);
"""
def init(conn):
    with conn.cursor() as c:
        c.execute(SCHEMA)
    conn.commit()
    register_vector(conn)

def upsert(conn,tenant,id,body,roles,embedding):
    with conn.cursor() as c:
        c.execute("""INSERT INTO rag_chunks VALUES (%s,%s,%s,%s,%s)
        ON CONFLICT (tenant,id) DO UPDATE SET body=excluded.body, roles=excluded.roles, embedding=excluded.embedding""",
        (tenant,id,body,roles,Vector(embedding)))
    conn.commit()

def search(conn,tenant,roles,embedding,limit):
    with conn.cursor() as c:
        c.execute("""SELECT id,body,1-(embedding <=> %s) AS similarity
        FROM rag_chunks WHERE tenant=%s AND roles && %s::text[]
        ORDER BY embedding <=> %s LIMIT %s""",
        (Vector(embedding),tenant,roles,Vector(embedding),limit))
        return c.fetchall()
