"""Group routers to pass to FastAPI"""

from fastapi import APIRouter

from app.api.v1.routers.example_item import router as example_router

api_router = APIRouter()

api_router.include_router(example_router, prefix="/example", tags=["Example"])
