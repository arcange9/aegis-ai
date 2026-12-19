# Aegis AI

Autonomous agent platform: FastAPI backend, pgvector memory, Celery scheduled tasks,
Telegram and WhatsApp channels, Next.js mission control UI. Runs with Docker Compose.

## Quick start

```bash
cp .env.example .env          # add OPENAI_API_KEY
docker compose up --build
```

- Mission Control UI: http://localhost:3000
- API docs: http://localhost:8000/docs
- Health: http://localhost:8000/api/v1/health

## WhatsApp webhook

Point Meta's webhook to `https://<your-host>/api/v1/webhook/whatsapp` and set
`WHATSAPP_VERIFY_TOKEN` to the same value in your Meta app.

Note: inbound messages are processed and returned in the HTTP response. To reply in
the chat itself you must call the Graph API send endpoint with an access token and the
sender's `wa_id`.

## Structure

```
backend/app/
  core/database.py        async SQLAlchemy engine and session
  models/memory.py        agent_memories table with a 1536-dim vector column
  agent/engine.py         OpenAI agent turn
  channels/               telegram bot, whatsapp webhook
  tasks/                  celery app plus the daily health-check beat
frontend/src/app/page.tsx mission control UI
```
