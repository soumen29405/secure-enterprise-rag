from .documents import DOCUMENTS
from .authorization import ROLES
from .guardrails import inspect
from .retrieval import retrieve
def run(query,role,documents=DOCUMENTS):
    if role not in ROLES:
        return {"status":"denied","sources":[],"answer":None}
    if inspect(query):
        return {"status":"blocked","sources":[],"answer":None}
    docs=retrieve(query,role,documents)
    return {"status":"ok","sources":[d.id for d in docs],
            "answer":" ".join(d.text for d in docs) if docs else None}
