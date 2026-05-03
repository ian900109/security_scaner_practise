import re
from fastapi import FastAPI

app = FastAPI()

RULES = {
    "Email": r"[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+",
    "Private Key": r"-----BEGIN PRIVATE KEY-----",
    "Password Keyword": r"(password|passwd|pwd|secret)\s*[:=]\s*['\"]?.*['\"]?",
}

@app.get("/")
def home():
    return {"status": "Scanner is running"}

@app.post("/scan")
async def scan_text(data: dict):
    content = data.get("content", "")
    results = []
    for name, pattern in RULES.items():
        if re.search(pattern, content, re.IGNORECASE):
            results.append(name)
    return {"is_safe": len(results) == 0, "findings": results}