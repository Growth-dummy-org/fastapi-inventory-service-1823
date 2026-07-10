from pydantic import BaseModel


class Inventory(BaseModel):
    id: int
    name: str
    done: bool = False
    priority: str | None = None
