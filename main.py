from fastapi import FastAPI
from contextlib import asynccontextmanager
from pydantic import BaseModel
from database import db_connect


class teloblya(BaseModel):
    login: str
    password: str
    product: str

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("Запускаюсь нахуй")
    zalupa = db_connect()
    if zalupa is None:
        print("пиздец, бд не подключена")
    else:
        print("бд подключена успешно")
    yield
    print("Выключаюсь нахой")


app = FastAPI(lifespan=lifespan)

@app.get("/login")
def login(teloebanoe: teloblya):
    return {
        "login": teloebanoe.login,
        "password": teloebanoe.password,
        "product": teloebanoe.product
    }

@app.get("/")
def read_root():
    return {"наху": "ди"}