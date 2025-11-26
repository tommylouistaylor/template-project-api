from fastapi import APIRouter

from app.models.schemas.example_item.response import ExampleItem

router = APIRouter()


@router.get("", response_model=ExampleItem)
async def get_api_base() -> ExampleItem:
    """Example endpoint"""
    return ExampleItem(message="Hello World")
