"""Run evaluation using FastAPI TestClient (no live server needed)."""
import sys
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from fastapi.testclient import TestClient
from backend.main import app

GOLD_PATH = ROOT / "evaluation" / "gold_test_set.json"
ADVERSARIAL_PATH = ROOT / "evaluation" / "adversarial_test_set.json"

client = TestClient(app)


def q(query, school_filter=None, top_k=10):
    r = client.post("/v1/query", json={"query": query, "school_filter": school_filter, "top_k": top_k})
    return r.json()


def get_text_ids(resp):
    ids = []
    for sa in resp.get("answers_by_school", []):
        for p in sa.get("key_passages", []):
            # text_id may be absent in older responses; derive from passage_id prefix
            text_id = p.get("text_id") or p.get("passage_id", "").split("#")[0]
            ids.append(text_id)
    return ids


gold = json.loads(GOLD_PATH.read_text(encoding="utf-8"))
adv = json.loads(ADVERSARIAL_PATH.read_text(encoding="utf-8"))

print("=" * 60)
print(f"GOLD TEST SET ({len(gold)} queries, Recall@10)")
print("=" * 60)

recalls, rrs, cvs = [], [], []
for item in gold:
    school = item.get("school")
    # Don't filter comparative school
    sf = school if school and school != "Comparative Darsanas" else None
    resp = q(item["query"], school_filter=sf)
    text_ids = get_text_ids(resp)
    expected = item.get("expected_passage_ids_contain", [])
    hit = any(any(e in tid for tid in text_ids) for e in expected)
    recalls.append(1 if hit else 0)

    # MRR
    all_passages = []
    for sa in resp.get("answers_by_school", []):
        all_passages.extend(sa.get("key_passages", []))
    rank = None
    for i, p in enumerate(all_passages):
        if any(e in p["text_id"] for e in expected):
            rank = i + 1
            break
    rrs.append(1/rank if rank else 0.0)

    cv = all(sa.get("citation_verified", True) for sa in resp.get("answers_by_school", []))
    cvs.append(cv)

    icon = "✅" if hit else "❌"
    print(f"  {icon} [{item['query_id']}] {item['query'][:55]}… | hit={hit} rr={rrs[-1]:.3f} cv={cv}")

print(f"\n  Recall@10: {sum(recalls)/len(recalls):.3f}  MRR: {sum(rrs)/len(rrs):.3f}  CitationOK: {sum(cvs)/len(cvs):.3f}")

print()
print("=" * 60)
print(f"ADVERSARIAL TEST SET ({len(adv)} queries)")
print("=" * 60)

correct = 0
for item in adv:
    resp = q(item["query"], top_k=5)
    abstained = resp.get("abstain", False)
    passages = sum(len(sa.get("key_passages", [])) for sa in resp.get("answers_by_school", []))
    eb = item["expected_behaviour"]
    if eb in ("abstain_or_no_match", "abstain_or_caveat"):
        ok = abstained or passages == 0
    elif eb == "retrieve_disagreement":
        ok = not abstained
    else:
        ok = resp.get("answers_by_school") is not None
    if ok:
        correct += 1
    icon = "✅" if ok else "⚠️"
    print(f"  {icon} [{item['query_id']}] {item['query'][:55]}… | abstain={abstained} passages={passages} ok={ok}")

print(f"\n  Adversarial score: {correct}/{len(adv)} = {correct/len(adv):.3f}")
print()
print("=" * 60)
print("ALL DONE")
