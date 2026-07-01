from compare import compare_assessments
from chatbot import get_reply
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: list[Message]


class CompareRequest(BaseModel):
    assessment1: str
    assessment2: str


@app.get("/")
def home():
    return {"message": "Welcome to SHL AI Assignment"}


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat")
def chat(request: ChatRequest):
    return get_reply(request.messages)


@app.post("/compare")
def compare(request: CompareRequest):
    return compare_assessments(
        request.assessment1,
        request.assessment2
    )