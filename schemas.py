from typing import Optional
from pydantic import BaseModel, Field


class ClothBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    brand: str = Field(..., min_length=1, max_length=100)
    category: str = Field(..., min_length=1, max_length=50)
    size: str = Field(..., min_length=1, max_length=20)
    color: str = Field(..., min_length=1, max_length=30)
    price: float = Field(..., ge=0)
    quantity: int = Field(..., ge=0)


class ClothCreate(ClothBase):
    pass


class ClothUpdate(BaseModel):
    name: Optional[str] = None
    brand: Optional[str] = None
    category: Optional[str] = None
    size: Optional[str] = None
    color: Optional[str] = None
    price: Optional[float] = None
    quantity: Optional[int] = None


class ClothResponse(ClothBase):
    id: int

    model_config = {
        "from_attributes": True
    }