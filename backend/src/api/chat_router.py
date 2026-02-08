from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session
from typing import List, Dict, Any
from ..database import get_session
from ..core.security import get_current_user_from_token
from ..api.deps import verify_user_id_match
from pydantic import BaseModel
import uuid
import time
import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

router = APIRouter(tags=["Chat"])

# Initialize OpenAI client
openai_api_key = os.getenv("OPENAI_API_KEY")
if not openai_api_key:
    print("WARNING: OPENAI_API_KEY environment variable is not set. Chat functionality will use simulated responses.")
    openai_client = None
else:
    openai_client = OpenAI(api_key=openai_api_key)

# Simple in-memory storage for conversations (in production, this would be in DB)
conversations_db = {}

class ChatRequest(BaseModel):
    message: str
    conversation_id: str = None

class ChatResponse(BaseModel):
    conversation_id: str
    response: str
    timestamp: float

@router.post("/{user_id}/chat", response_model=ChatResponse)
def chat_with_assistant(
    user_id: str,
    chat_request: ChatRequest,
    _: bool = Depends(verify_user_id_match),
    session: Session = Depends(get_session)
):
    """
    Chat endpoint that simulates an AI assistant response.
    In a real implementation, this would connect to an LLM service.
    """

    # Create or retrieve conversation
    conversation_id = chat_request.conversation_id or str(uuid.uuid4())
    
    if conversation_id not in conversations_db:
        conversations_db[conversation_id] = {
            "user_id": user_id,
            "messages": []
        }
    
    # Add user message to conversation
    conversations_db[conversation_id]["messages"].append({
        "role": "user",
        "content": chat_request.message,
        "timestamp": time.time()
    })
    
    # Generate AI response using OpenAI if available
    if openai_client:
        try:
            # Prepare messages for the API call, including conversation history
            # Exclude the current user message since we'll add it explicitly
            api_messages = []
            for msg in conversations_db[conversation_id]["messages"][:-1]:  # All messages except the last one (current user message)
                api_messages.append({"role": msg["role"], "content": msg["content"]})
            
            # Add the current user message
            api_messages.append({"role": "user", "content": chat_request.message})

            # Call OpenAI API
            response = openai_client.chat.completions.create(
                model="gpt-3.5-turbo",  # You can change this to gpt-4 if preferred
                messages=api_messages
            )
            
            ai_response = response.choices[0].message.content
        except Exception as e:
            # Fallback to error message if API call fails
            ai_response = f"Sorry, I encountered an error processing your request: {str(e)}"
    else:
        # Fallback to simulated response if OpenAI is not configured
        ai_response = f"I received your message: '{chat_request.message}'. This is a simulated response from the AI assistant because OpenAI is not configured."

    # Add AI response to conversation
    conversations_db[conversation_id]["messages"].append({
        "role": "assistant",
        "content": ai_response,
        "timestamp": time.time()
    })
    
    return ChatResponse(
        conversation_id=conversation_id,
        response=ai_response,
        timestamp=time.time()
    )

@router.get("/{user_id}/chat/history")
def get_chat_history(
    user_id: str,
    conversation_id: str,
    _: bool = Depends(verify_user_id_match),
    session: Session = Depends(get_session)
):
    """
    Retrieve chat history for a specific conversation.
    """
    
    if conversation_id not in conversations_db:
        return {"messages": []}
    
    # Check if conversation belongs to user
    if conversations_db[conversation_id]["user_id"] != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden: You can only access your own conversations."
        )
    
    return {
        "conversation_id": conversation_id,
        "messages": conversations_db[conversation_id]["messages"]
    }

@router.post("/{user_id}/chat/conversation")
def create_conversation(
    user_id: str,
    current_user: Dict = Depends(get_current_user_from_token),
    session: Session = Depends(get_session)
):
    """
    Create a new conversation.
    """
    # Verify that the authenticated user matches the requested user_id
    if current_user.get("sub") != user_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access forbidden: User ID mismatch. You can only access your own resources."
        )
    
    conversation_id = str(uuid.uuid4())
    conversations_db[conversation_id] = {
        "user_id": user_id,
        "messages": [],
        "created_at": time.time()
    }
    
    return {
        "conversation_id": conversation_id,
        "user_id": user_id,
        "created_at": time.time()
    }