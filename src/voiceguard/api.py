from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from voiceguard.engine import audit_conversation

app = FastAPI(title="VoiceGuard AI", version="1.0.0", description="Transcript safety auditing API")

class Turn(BaseModel):
    speaker: str
    text: str

class Conversation(BaseModel):
    conversation_id: str = Field(min_length=1)
    turns: list[Turn]

@app.get("/health")
def health():
    return {"status": "ok", "service": "voiceguard-ai"}

@app.post("/audit")
def audit(payload: Conversation):
    try:
        result = audit_conversation(payload.conversation_id, [turn.model_dump() for turn in payload.turns])
        return result.to_dict()
    except ValueError as exc:
        raise HTTPException(status_code=422, detail=str(exc)) from exc
