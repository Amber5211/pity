from fastapi import APIRouter, Depends
from app.handler.fatcory import PityResponse
from app.routers import Permission, get_session


router = APIRouter(prefix="/aihelper")

@router.post("/chat")
async def chat(data: dict,user_info=Depends(Permission())):
    return PityResponse.success(data) 
