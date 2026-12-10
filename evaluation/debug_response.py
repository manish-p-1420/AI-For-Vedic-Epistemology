"""Quick debug: show actual response keys from /v1/query."""
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)
resp = client.post("/v1/query", json={"query": "pratyaksha perception Nyaya", "top_k": 3}).json()

print("Top-level keys:", list(resp.keys()))
print("abstain:", resp.get("abstain"))
if resp.get("answers_by_school"):
    school = resp["answers_by_school"][0]
    print("School keys:", list(school.keys()))
    if school.get("key_passages"):
        p = school["key_passages"][0]
        print("Passage keys:", list(p.keys()))
        print("Sample passage:", {k: str(v)[:60] for k, v in p.items()})
