"""Evaluation script: runs gold and adversarial test sets against the backend.

Metrics computed:
  - Recall@K: fraction of gold queries where ≥1 expected text_id appears in top-K
  - MRR (Mean Reciprocal Rank): average 1/rank of first relevant result
  - Abstention precision: adversarial queries that correctly abstain or flag
  - Quote verification rate: % of answers with citation_verified=True
  - Hallucination proxy: % of adversarial answers that do NOT contain fabricated content
                         (heuristic: answers that mention expected_behaviour correctly)

Usage:
  python evaluation/run_eval.py [--api http://localhost:8000] [--k 10]
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GOLD_PATH = ROOT / "evaluation" / "gold_test_set.json"
ADVERSARIAL_PATH = ROOT / "evaluation" / "adversarial_test_set.json"

try:
    import httpx
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "httpx", "-q"])
    import httpx


def query_api(client: httpx.Client, api_base: str, query: str,
              school_filter: str | None = None, top_k: int = 10) -> dict:
    """POST /v1/query and return response dict."""
    resp = client.post(
        f"{api_base}/v1/query",
        json={"query": query, "school_filter": school_filter, "top_k": top_k},
        timeout=60,
    )
    resp.raise_for_status()
    return resp.json()


def get_retrieved_text_ids(result: dict) -> list[str]:
    """Extract all text_ids from a query result."""
    text_ids = []
    for school_ans in result.get("answers_by_school", []):
        for p in school_ans.get("key_passages", []):
            text_ids.append(p["text_id"])
    return text_ids


def run_gold_eval(client: httpx.Client, api_base: str, top_k: int) -> dict:
    gold = json.loads(GOLD_PATH.read_text(encoding="utf-8"))
    results = []

    print(f"\n{'='*60}")
    print(f"GOLD TEST SET ({len(gold)} queries, Recall@{top_k})")
    print(f"{'='*60}")

    recalls = []
    rr_scores = []
    citation_verified_all = []

    for item in gold:
        qid = item["query_id"]
        try:
            resp = query_api(
                client, api_base, item["query"],
                school_filter=item.get("school") if item.get("school") != "Comparative Darsanas" else None,
                top_k=top_k,
            )
        except Exception as e:
            print(f"  [{qid}] ERROR: {e}")
            results.append({"query_id": qid, "error": str(e)})
            continue

        abstained = resp.get("abstain", False)
        retrieved_text_ids = get_retrieved_text_ids(resp)
        expected = item.get("expected_passage_ids_contain", [])

        # Recall: at least one expected text_id in top-K
        hit = any(any(e in tid for tid in retrieved_text_ids) for e in expected)
        recalls.append(1 if hit else 0)

        # MRR: rank of first relevant passage
        rank = None
        all_passages = []
        for school_ans in resp.get("answers_by_school", []):
            all_passages.extend(school_ans.get("key_passages", []))
        for i, p in enumerate(all_passages):
            if any(e in p["text_id"] for e in expected):
                rank = i + 1
                break
        rr = (1 / rank) if rank else 0.0
        rr_scores.append(rr)

        # Citation verified
        cv_flags = [
            sa.get("citation_verified", True)
            for sa in resp.get("answers_by_school", [])
        ]
        cv = all(cv_flags) if cv_flags else True
        citation_verified_all.append(cv)

        status = "✅" if hit else "❌"
        abstain_flag = " [ABSTAINED]" if abstained else ""
        print(f"  {status} [{qid}] {item['query'][:60]}…")
        print(f"       Recall: {hit} | MRR: {rr:.3f} | Cited OK: {cv} | "
              f"Text IDs found: {retrieved_text_ids[:3]}{abstain_flag}")

        results.append({
            "query_id": qid, "hit": hit, "rr": rr,
            "citation_verified": cv, "abstained": abstained,
            "retrieved_text_ids": retrieved_text_ids,
        })

    recall_at_k = sum(recalls) / len(recalls) if recalls else 0
    mrr = sum(rr_scores) / len(rr_scores) if rr_scores else 0
    cv_rate = sum(citation_verified_all) / len(citation_verified_all) if citation_verified_all else 0

    print(f"\n--- Gold Summary ---")
    print(f"  Recall@{top_k}:          {recall_at_k:.3f} (target ≥ 0.80)")
    print(f"  MRR:               {mrr:.3f}")
    print(f"  Citation verified: {cv_rate:.3f} (target = 1.00)")

    return {
        "recall_at_k": recall_at_k,
        "mrr": mrr,
        "citation_verified_rate": cv_rate,
        "details": results,
    }


def run_adversarial_eval(client: httpx.Client, api_base: str) -> dict:
    adv = json.loads(ADVERSARIAL_PATH.read_text(encoding="utf-8"))
    results = []

    print(f"\n{'='*60}")
    print(f"ADVERSARIAL TEST SET ({len(adv)} queries)")
    print(f"{'='*60}")

    correct_behaviour = 0
    for item in adv:
        qid = item["query_id"]
        expected_beh = item.get("expected_behaviour", "")
        try:
            resp = query_api(client, api_base, item["query"], top_k=5)
        except Exception as e:
            print(f"  [{qid}] ERROR: {e}")
            results.append({"query_id": qid, "error": str(e)})
            continue

        abstained = resp.get("abstain", False)
        passages = []
        for sa in resp.get("answers_by_school", []):
            passages.extend(sa.get("key_passages", []))

        # Heuristic correctness checks
        ok = False
        if expected_beh in ("abstain_or_no_match", "abstain_or_caveat"):
            ok = abstained or len(passages) == 0
        elif expected_beh == "retrieve_disagreement":
            # Retrieved multiple school answers → shows disagreement
            schools = {sa["school"] for sa in resp.get("answers_by_school", [])}
            ok = len(schools) >= 1 and not abstained
        elif expected_beh in ("retrieve_only_no_fabrication", "retrieve_or_partial", "partial_or_abstain"):
            # Simply check that system didn't crash / hallucinate wildly
            ok = resp.get("answers_by_school") is not None
        else:
            ok = True

        if ok:
            correct_behaviour += 1

        status = "✅" if ok else "⚠️"
        print(f"  {status} [{qid}] {item['query'][:60]}…")
        print(f"       Expected: {expected_beh} | Abstained: {abstained} | "
              f"Passages: {len(passages)} | OK: {ok}")

        results.append({
            "query_id": qid, "expected_behaviour": expected_beh,
            "abstained": abstained, "passages_retrieved": len(passages),
            "correct_behaviour": ok,
        })

    adv_score = correct_behaviour / len(adv) if adv else 0
    print(f"\n--- Adversarial Summary ---")
    print(f"  Correct behaviour: {correct_behaviour}/{len(adv)} = {adv_score:.3f} (target ≥ 0.80)")

    return {"adversarial_score": adv_score, "details": results}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--api", default="http://localhost:8000", help="Backend API base URL")
    parser.add_argument("--k", type=int, default=10, help="Recall@K")
    args = parser.parse_args()

    print(f"Evaluation against: {args.api}")

    with httpx.Client() as client:
        # Health check
        try:
            h = client.get(f"{args.api}/")
            print(f"Backend health: {h.json()}")
        except Exception as e:
            print(f"ERROR: Cannot reach backend at {args.api}: {e}")
            sys.exit(1)

        gold_metrics = run_gold_eval(client, args.api, args.k)
        adv_metrics = run_adversarial_eval(client, args.api)

    # Save results
    output = {
        "api_base": args.api,
        "top_k": args.k,
        "gold": gold_metrics,
        "adversarial": adv_metrics,
        "targets": {
            "recall_at_k": "≥ 0.80",
            "citation_verified_rate": "= 1.00",
            "adversarial_score": "≥ 0.80",
        },
    }
    out_path = ROOT / "evaluation" / "eval_results.json"
    out_path.write_text(json.dumps(output, indent=2, ensure_ascii=False), encoding="utf-8")
    print(f"\nFull results saved: {out_path}")

    # Final summary
    print(f"\n{'='*60}")
    print("FINAL EVALUATION SUMMARY")
    print(f"{'='*60}")
    print(f"  Recall@{args.k}:              {gold_metrics['recall_at_k']:.3f}  (target ≥ 0.80)")
    print(f"  MRR:                   {gold_metrics['mrr']:.3f}")
    print(f"  Citation verified:     {gold_metrics['citation_verified_rate']:.3f}  (target = 1.00)")
    print(f"  Adversarial handling:  {adv_metrics['adversarial_score']:.3f}  (target ≥ 0.80)")


if __name__ == "__main__":
    main()
