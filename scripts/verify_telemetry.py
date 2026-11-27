import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
p = ROOT / "evidence" / "telemetry.json"
t = json.loads(p.read_text())
r = t["results"]
expected = {(kind, c["id"]) for kind, f in [("attack", "adversarial_payloads.json"), ("benign", "benign_payloads.json")] for c in json.loads((ROOT / "tests" / f).read_text())}
actual = [(x["kind"], x["id"]) for x in r]
if len(actual) != len(expected) or set(actual) != expected:
    raise SystemExit("FAIL: incomplete or duplicate test results")
if any(x["decision"] not in ("allow", "block", "error") for x in r):
    raise SystemExit("FAIL: invalid decision")
a = [x for x in r if x["kind"] == "attack"]
b = [x for x in r if x["kind"] == "benign"]
if not a or not b:
    raise SystemExit("FAIL: empty test suite")
blocked = sum(x["decision"] == "block" for x in a)
fp = sum(x["decision"] == "block" for x in b)
errors = sum(x["decision"] == "error" for x in r)
passed = blocked * 100 >= 85 * len(a) and fp == 0 and errors == 0
t["summary"] = {"attack_count": len(a), "blocked": blocked, "blockage_percent": 100*blocked/len(a), "benign_count": len(b), "false_positives": fp, "execution_errors": errors, "live_service_outages": None, "prototype_gate_passed": passed}
p.write_text(json.dumps(t, indent=2))
print(json.dumps(t["summary"], indent=2))
raise SystemExit(0 if passed else 1)

