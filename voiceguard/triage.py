"""VoiceGuard Concierge: Twilio Voice AI TwiML & intent triage engine."""
from typing import Dict, Any


def triage_utterance(transcript: str) -> Dict[str, Any]:
    t = (transcript or "").lower()
    if any(w in t for w in ("fraud", "unauthorized", "stolen", "scam")):
        return {"intent": "URGENT_SECURITY", "priority": "P1", "twiml_action": "escalate_human"}
    if any(w in t for w in ("balance", "status", "hours")):
        return {"intent": "SELF_SERVICE", "priority": "P3", "twiml_action": "respond_ai"}
    return {"intent": "GENERAL_SUPPORT", "priority": "P2", "twiml_action": "collect_details"}
