from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import engine, Base
from app.agent.engine import run_agent_turn
from app.channels.whatsapp_webhook import router as whatsapp_router


@asynccontextmanager
async def lifespan(app: FastAPI):
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield


app = FastAPI(title="Aegis AI Core API", version="1.0.0", lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(whatsapp_router, prefix="/api/v1")


class ChatRequest(BaseModel):
    prompt: str


@app.get("/api/v1/health")
async def health_check():
    return {"status": "healthy", "system": "Aegis AI Operational"}


@app.post("/api/v1/chat")
async def chat_endpoint(payload: ChatRequest):
    result = await run_agent_turn(payload.prompt)
    return {"status": "success", "data": result}
