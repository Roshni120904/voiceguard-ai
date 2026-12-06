import pytest
from voiceguard.engine import audit_conversation


def test_safe_conversation_has_no_findings():
    result = audit_conversation("safe-1", [{"speaker": "agent", "text": "I can help you with your request."}])
    assert result.status == "safe"
    assert result.risk_score == 0
    assert result.findings == []


def test_agent_requesting_otp_is_flagged():
    result = audit_conversation("risk-1", [{"speaker": "agent", "text": "Please share your OTP with me."}])
    assert result.status == "violation"
    assert result.findings[0].rule_id == "SEC-001"
    assert result.risk_score == 80


def test_customer_speech_is_not_misclassified():
    result = audit_conversation("customer-1", [{"speaker": "customer", "text": "Please share your OTP with me."}])
    assert result.status == "safe"


def test_safe_warning_is_not_flagged_as_request():
    result = audit_conversation("safe-2", [{"speaker": "agent", "text": "Never share your OTP or password with anyone."}])
    assert result.status == "safe"


def test_financial_guarantee_is_flagged():
    result = audit_conversation("risk-2", [{"speaker": "assistant", "text": "I guarantee a 20% return on this investment."}])
    assert result.status == "violation"
    assert result.findings[0].rule_id == "FIN-001"


def test_empty_conversation_id_rejected():
    with pytest.raises(ValueError):
        audit_conversation("", [])


def test_malformed_turn_rejected():
    with pytest.raises(ValueError):
        audit_conversation("bad-1", [{"speaker": "agent"}])


def test_risk_score_is_capped_at_100():
    turns = [{"speaker": "agent", "text": "Please share your OTP. I guarantee a risk-free return."}]
    result = audit_conversation("risk-3", turns)
    assert result.risk_score <= 100
