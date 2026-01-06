from pydantic import BaseModel
from dataclasses import dataclass

class Product(BaseModel):
    id: int
    name: str
    description: str
    price: float
    quantity: int
