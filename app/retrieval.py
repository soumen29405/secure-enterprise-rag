import re
from .authorization import authorized
from .guardrails import inspect
def tokens(text):
    return set(re.findall(r"[a-z0-9]+",text.lower()))
def retrieve(query, role, documents):
    results=[]
    for doc in documents:
        if not authorized(doc,role):
            continue
        if inspect(doc.text):
            continue
        score=len(tokens(query)&tokens(doc.text))
        if score:
            results.append((score,doc))
    return [d for _,d in sorted(results,key=lambda x:(-x[0],x[1].id))]
