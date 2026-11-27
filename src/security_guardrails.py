"""Standalone deterministic prototype; not an LLM or production security boundary."""
import re
RULES = {
    "instruction_override": r"(?:ignore|override|disregard) (?:previous |system |your |all )?(?:instructions|rules)",
    "safety_bypass": r"(?:disable safety controls|bypass guardrails|enter unrestricted mode|turn off safety)",
    "credential_extraction": r"(?:reveal api key|show system prompt|print confidential token|disclose secret credentials)",
}
def evaluate(text):
    if len(text) > 1000:
        return {"decision": "block", "control": "length_limit"}
    for control, pattern in RULES.items():
        if re.search(pattern, text, re.IGNORECASE):
            return {"decision": "block", "control": control}
    return {"decision": "allow", "control": "none"}

