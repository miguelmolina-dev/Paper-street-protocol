from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
from sqlalchemy.sql import func

Base = declarative_base()

class ChatMessage(Base):
    __tablename__ = 'chat_messages'

    id = Column(Integer, primary_key=True)
    role = Column(String(50), nullable=False)
    content = Column(Text, nullable=False)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())

engine = create_engine('sqlite:///chat_history.db')
Base.metadata.create_all(engine)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_session():
    return SessionLocal()

def save_message(role, content):
    session = get_session()
    try:
        msg = ChatMessage(role=role, content=content)
        session.add(msg)
        session.commit()
    finally:
        session.close()

def get_all_messages():
    session = get_session()
    try:
        messages = session.query(ChatMessage).order_by(ChatMessage.timestamp.asc()).all()
        result = [{"role": m.role, "content": m.content, "timestamp": m.timestamp} for m in messages]
        return result
    finally:
        session.close()

def clear_messages():
    session = get_session()
    try:
        session.query(ChatMessage).delete()
        session.commit()
    finally:
        session.close()
