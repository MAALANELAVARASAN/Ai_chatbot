from fastapi import FastAPI
from pydantic import BaseModel

from response import chatbot_response

app = FastAPI()


class ChatRequest(BaseModel):
    message: str
    domain: str


@app.get('/')
def home():
    return {
        'message': 'AI FAQ Chatbot API Running'
    }


@app.post('/chat')
def chat(request: ChatRequest):

    response = chatbot_response(
        request.message,
        request.domain
    )

    return {
        'response': response
    }