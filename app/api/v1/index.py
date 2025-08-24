from fastapi import APIRouter

router = APIRouter()
@router.get("/")
async def index() -> dict:
    return {"message": "Hello, World!"}

@router.get("/ping")
async def ping() -> dict:
    return {"message": "pong!"}

@router.get("/test")
async def test() -> dict:
    return {"message": "hello world!"}