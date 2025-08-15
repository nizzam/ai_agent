from typing import List
from fastapi import APIRouter, Depends
from sqlmodel import Session, select

from api.db import get_session
from .models import ChatMessagePayload, ChatMessage, ChatMessageListItem

router = APIRouter()

@router.get("/")
def chat_health():
    return {"status": "Ok"}

# /api/chats/recent/
# curl http://localhost:8080/api/chats/recent
@router.get("/recent", response_model=List[ChatMessageListItem])
def chat_list_messages(session: Session = Depends(get_session)):
    query = select(ChatMessage)
    results = session.exec(query).fetchall()[:10]
    return results

# HTTP POST --> payload = {message: payload}
# curl -X POST "http://localhost:8080/api/chats/" -H "Content-Type: application/json" -d '{"message": "Hello, world!"}'
# curl -X POST -d '{"message": "Hello, world!"}' -H "Content-Type: application/json" http://localhost:8080/api/chats/
@router.post("/", response_model=ChatMessage)
def chat_create_message(
        payload: ChatMessagePayload,
        session: Session = Depends(get_session)
    ):

    data = payload.model_dump() #pydantic --> dict
    obj = ChatMessage.model_validate(data)
    # ready to store in db
    session.add(obj)
    session.commit()
    session.refresh(obj)
    # ensure the id/primary key added to the obj instances
    return obj
