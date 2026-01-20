from fastapi import FastAPI, Body, Request
from contextlib import asynccontextmanager

from fastapi.middleware.cors import CORSMiddleware

from database import Base, engine, get_user_requests, add_request_data
from lm_client import get_answer_from_lm

import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Запуск приложения...")

    Base.metadata.create_all(engine)
    print("Таблицы БД созданы")

    if not settings.settings.api_key:
        print("⚠️  ВНИМАНИЕ: OPENROUTER_API_KEY не установлен!")
        print("   Создайте файл .env с переменной OPENROUTER_API_KEY")

    yield

    print("Завершение работы")


app = FastAPI(
    title="AI Chat",
    lifespan=lifespan
)


@app.get("/requests")
def get_my_requests(request: Request):
    user_ip_address = request.client.host
    print(f"{user_ip_address}")
    user_requests = get_user_requests(ip_address=user_ip_address)
    return user_requests


@app.post("/requests")
def send_prompt(
        request: Request,
        prompt: str = Body(embed=True)
):
    user_ip_address = request.client.host
    answer = get_answer_from_lm(prompt)
    add_request_data(
        ip_address=user_ip_address,
        prompt=prompt,
        response=answer
    )
    return {"answer": answer}


app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5500"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)
