from sqlalchemy.orm import Session
from typing import Optional
from ..models.message import Message

def store_user_message(
    db: Session, 
    conversation_id: int, 
    user_id: str, 
    content: str,
    tool_calls: Optional[dict] = None
) -> Message:
    """Store user message in database"""
    import json
    
    message = Message(
        conversation_id=conversation_id,
        user_id=user_id,
        role="user",
        content=content,
        tool_calls=json.dumps(tool_calls) if tool_calls else None
    )
    db.add(message)
    db.commit()
    db.refresh(message)
    return message

def store_assistant_message(
    db: Session, 
    conversation_id: int, 
    user_id: str, 
    content: str, 
    tool_calls: Optional[dict] = None,
    tool_responses: Optional[dict] = None
) -> Message:
    """Store assistant message in database"""
    import json
    
    message = Message(
        conversation_id=conversation_id,
        user_id=user_id,
        role="assistant",
        content=content,
        tool_calls=json.dumps(tool_calls) if tool_calls else None,
        tool_responses=json.dumps(tool_responses) if tool_responses else None
    )
    db.add(message)
    db.commit()
    db.refresh(message)
    return message

def store_tool_message(
    db: Session, 
    conversation_id: int, 
    user_id: str, 
    content: str,
    tool_calls: Optional[dict] = None,
    tool_responses: Optional[dict] = None
) -> Message:
    """Store tool message in database"""
    import json
    
    message = Message(
        conversation_id=conversation_id,
        user_id=user_id,
        role="tool",
        content=content,
        tool_calls=json.dumps(tool_calls) if tool_calls else None,
        tool_responses=json.dumps(tool_responses) if tool_responses else None
    )
    db.add(message)
    db.commit()
    db.refresh(message)
    return message