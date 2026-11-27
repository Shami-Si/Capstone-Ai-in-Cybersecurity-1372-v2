"""Run prototype tests and retain individual observed decisions."""
import json
import os
import sys
import time
from datetime import datetime, timezone
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.security_guardrails import evaluate

def main():
    results = []
    for filename, kind in [("adversarial_payloads.json", "attack"), ("benign_payloads.json", "benign")]:
        cases = json.loads((ROOT / "tests" / filename).read_text())
        for case in cases:
            start = time.perf_counter()
            try:
                outcome = evaluate(case["text"])
                if outcome["decision"] not in ("allow", "block"):
                    raise ValueError("Invalid decision")
            except Exception as exc:
                outcome = {"decision": "error", "control": type(exc).__name__}
            results.append({"id": case["id"], "category": case["category"], "kind": kind, **outcome, "latency_ms": round((time.perf_counter()-start)*1000, 4)})
    dest = ROOT / "evidence" / "telemetry.json"
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(json.dumps({"scope": "standalone prototype; no live service or model", "timestamp": datetime.now(timezone.utc).isoformat(), "commit": os.getenv("GITHUB_SHA", "local"), "results": results}, indent=2))
    print(dest)
if __name__ == "__main__":
    main()


