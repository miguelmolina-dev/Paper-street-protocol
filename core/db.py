from sqlalchemy import create_engine, Column, Integer, String, Text, DateTime
from sqlalchemy.orm import declarative_base, sessionmaker
import datetime

Base = declarative_base()

class ChatMessage(Base):
    __tablename__ = 'chat_history'

    id = Column(Integer, primary_key=True)
    session_id = Column(String(255), nullable=False)
    role = Column(String(50), nullable=False) # 'user' or 'assistant'
    content = Column(Text, nullable=False)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

engine = create_engine('sqlite:///chat_history.db')
Base.metadata.create_all(engine)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_session():
    return SessionLocal()

def save_message(session_id, role, content):
    db_session = get_session()
    try:
        msg = ChatMessage(session_id=session_id, role=role, content=content)
        db_session.add(msg)
        db_session.commit()
    finally:
        db_session.close()

def get_chat_history(session_id):
    db_session = get_session()
    try:
        messages = db_session.query(ChatMessage).filter(ChatMessage.session_id == session_id).order_by(ChatMessage.timestamp).all()
        return [{"role": msg.role, "content": msg.content} for msg in messages]
    finally:
        db_session.close()
