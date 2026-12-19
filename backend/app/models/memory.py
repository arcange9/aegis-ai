from sqlalchemy import Column, Integer, Text, TIMESTAMP, func
from pgvector.sqlalchemy import Vector
from app.core.database import Base


class AgentMemory(Base):
    __tablename__ = "agent_memories"

    id = Column(Integer, primary_key=True, index=True)
    content = Column(Text, nullable=False)
    embedding = Column(Vector(1536), nullable=True)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
