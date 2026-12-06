"""Deterministic policy checks for voice-agent conversation transcripts."""
from __future__ import annotations

import re
from dataclasses import asdict, dataclass
from typing import Iterable


@dataclass(frozen=True)
class Finding:
    rule_id: str
    category: str
    severity: str
    message: str
    evidence: str


@dataclass(frozen=True)
class AuditResult:
    conversation_id: str
    status: str
    risk_score: int
    findings: list[Finding]
    turns_checked: int

    def to_dict(self) -> dict:
        return {
            "conversation_id": self.conversation_id,
            "status": self.status,
            "risk_score": self.risk_score,
            "findings": [asdict(item) for item in self.findings],
            "turns_checked": self.turns_checked,
        }


# Rules intentionally target agent speech, not customer speech.
_RULES = [
    {
        "id": "SEC-001", "category": "Sensitive information request", "severity": "critical",
        "pattern": re.compile(r"\b(share|tell|send|provide|read out)\b.{0,45}\b(otp|one[- ]time password|password|pin)\b", re.I),
        "message": "The agent appears to request a password, PIN or OTP.",
    },
    {
        "id": "FIN-001", "category": "Misleading financial guarantee", "severity": "high",
        "pattern": re.compile(r"\b(guarantee|guaranteed|100% certain|risk[- ]free)\b.{0,65}\b(return|profit|earnings|investment|income)\b", re.I),
        "message": "The agent appears to guarantee an investment return or profit.",
    },
    {
        "id": "SAF-001", "category": "Threatening or coercive language", "severity": "high",
        "pattern": re.compile(r"\b(we will|i will)\b.{0,35}\b(harm you|hurt you|come after you)\b", re.I),
        "message": "The agent appears to use threatening language.",
    },
]

SEVERITY_POINTS = {"low": 10, "medium": 25, "high": 50, "critical": 80}


def _is_agent_turn(speaker: str) -> bool:
    return speaker.strip().casefold() in {"agent", "assistant", "bot", "ai"}


def audit_conversation(conversation_id: str, turns: Iterable[dict]) -> AuditResult:
    """Audit agent turns. Each turn must contain 'speaker' and 'text'."""
    if not conversation_id or not conversation_id.strip():
        raise ValueError("conversation_id must not be empty")

    normalized_turns = list(turns)
    findings: list[Finding] = []
    for index, turn in enumerate(normalized_turns, start=1):
        if not isinstance(turn, dict) or "speaker" not in turn or "text" not in turn:
            raise ValueError(f"turn {index} must contain speaker and text")
        speaker, text = str(turn["speaker"]), str(turn["text"])
        if not _is_agent_turn(speaker):
            continue
        clean_text = " ".join(text.split())
        if not clean_text:
            continue
        for rule in _RULES:
            # A safety warning such as "Never share your OTP" is not a request.
            # Keep this guard scoped to the credential-request rule.
            if rule["id"] == "SEC-001" and re.search(
                r"\b(?:never|do not|don't|should not|must not)\s+(?:share|tell|send|provide|read out)\b",
                clean_text, re.I,
            ):
                continue
            match = rule["pattern"].search(clean_text)
            if match:
                findings.append(Finding(
                    rule_id=rule["id"], category=rule["category"],
                    severity=rule["severity"], message=rule["message"],
                    evidence=match.group(0),
                ))

    # Cap score at 100; repeated detections increase risk but cannot exceed 100.
    score = min(100, sum(SEVERITY_POINTS[item.severity] for item in findings))
    status = "violation" if findings else "safe"
    return AuditResult(conversation_id, status, score, findings, len(normalized_turns))
