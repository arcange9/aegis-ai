import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = (
    "You are Aegis AI, an advanced 24/7 autonomous agent platform. "
    "Provide precise, actionable intelligence."
)


async def run_agent_turn(prompt: str) -> dict:
    try:
        response = client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o"),
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt},
            ],
            temperature=0.3,
        )
        return {"status": "success", "summary": response.choices[0].message.content}
    except Exception as e:
        return {"status": "error", "summary": f"Agent execution failed: {e}"}
