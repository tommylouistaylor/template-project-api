from pydantic import BaseModel


class ExampleItem(BaseModel):
    message: str
