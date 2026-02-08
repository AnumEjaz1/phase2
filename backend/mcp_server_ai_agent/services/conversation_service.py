from sqlalchemy.orm import Session
from typing import List
from ..models.message import Message
from ..models.conversation import Conversation

def get_conversation_history(db: Session, conversation_id: int, user_id: str) -> List[Message]:
    """Fetch conversation history from database"""
    messages = db.query(Message).filter(
        Message.conversation_id == conversation_id,
        Message.user_id == user_id
    ).order_by(Message.timestamp).all()
    return messages

def build_agent_context(messages: List[Message]) -> List[dict]:
    """Build context for agent from conversation history"""
    context = []
    for msg in messages:
        message_dict = {"role": msg.role, "content": msg.content}
        if msg.tool_calls:
            try:
                import json
                message_dict["tool_calls"] = json.loads(msg.tool_calls)
            except:
                pass
        context.append(message_dict)
    return context

def create_new_conversation(db: Session, user_id: str, title: str = None) -> Conversation:
    """Create a new conversation"""
    conversation = Conversation(
        user_id=user_id,
        title=title
    )
    db.add(conversation)
    db.commit()
    db.refresh(conversation)
    return conversation