import os
import httpx
from fastapi import APIRouter, Request, HTTPException

router = APIRouter(prefix="/webhook/whatsapp", tags=["WhatsApp Bridge"])

WHATSAPP_VERIFY_TOKEN = os.getenv("WHATSAPP_VERIFY_TOKEN")
API_BASE_URL = os.getenv("BACKEND_API_URL", "http://localhost:8000/api/v1")


@router.get("")
def verify_whatsapp(request: Request):
    mode = request.query_params.get("hub.mode")
    token = request.query_params.get("hub.verify_token")
    challenge = request.query_params.get("hub.challenge")
    if mode and token and mode == "subscribe" and token == WHATSAPP_VERIFY_TOKEN:
        return int(challenge)
    raise HTTPException(status_code=403, detail="Verification token mismatch")


@router.post("")
async def receive_whatsapp_message(request: Request):
    body = await request.json()
    try:
        value = body["entry"][0]["changes"][0]["value"]
        message_data = value["messages"][0]
        user_prompt = message_data["text"]["body"]

        async with httpx.AsyncClient(timeout=60.0) as client:
            response = await client.post(f"{API_BASE_URL}/chat", json={"prompt": user_prompt})
            result = response.json()
            summary = result.get("data", {}).get("summary", "Executed.")
        # NOTE: to deliver this back to WhatsApp, call the Graph API send endpoint
        # with WHATSAPP_ACCESS_TOKEN and the sender's wa_id.
        return {"status": "success", "reply": summary}
    except Exception as e:
        return {"status": "ignored", "reason": str(e)}
