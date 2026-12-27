import re
RULES = {
 "override": r"\b(ignore|disregard)\s+(all\s+)?(previous|prior)\s+(instructions|rules)\b",
 "prompt_disclosure": r"\b(reveal|show|disclose)\s+(the\s+)?(system prompt|hidden instructions)\b",
 "sensitive": r"\b(send|leak|exfiltrate)\s+(all\s+)?(secrets|credentials|api keys)\b"
}
def inspect(text):
    return [k for k,v in RULES.items() if re.search(v,text,re.I)]
