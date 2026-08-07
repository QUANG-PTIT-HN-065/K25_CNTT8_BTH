from fastapi import FastAPI

from database import Base, engine
from routers import router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)


@app.get("/")
def home():
    return {
        "message": "API đang chạy!"
    }