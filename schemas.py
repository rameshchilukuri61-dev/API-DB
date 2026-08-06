from typing import Optional
from pydantic import BaseModel, Field


# ==========================================
# CLOTH BASE
# ==========================================

class ClothBase(BaseModel):

    name: str = Field(..., min_length=1, max_length=100)
    brand: str = Field(..., min_length=1, max_length=100)
    category: str = Field(..., min_length=1, max_length=50)
    size: str = Field(..., min_length=1, max_length=20)
    color: str = Field(..., min_length=1, max_length=30)

    price: float = Field(..., ge=0)
    quantity: int = Field(..., ge=0)


# ==========================================
# CREATE CLOTH
# ==========================================

class ClothCreate(ClothBase):
    pass


# ==========================================
# UPDATE CLOTH
# ==========================================

class ClothUpdate(BaseModel):

    name: Optional[str] = None
    brand: Optional[str] = None
    category: Optional[str] = None
    size: Optional[str] = None
    color: Optional[str] = None
    price: Optional[float] = None
    quantity: Optional[int] = None


# ==========================================
# CLOTH RESPONSE
# ==========================================

class ClothResponse(ClothBase):

    id: int

    model_config = {
        "from_attributes": True
    }


# ==========================================
# USER REGISTER
# ==========================================

class UserCreate(BaseModel):

    username: str
    email: str
    password: str

    is_admin: bool = False
    is_active: bool = True


# ==========================================
# USER LOGIN
# ==========================================

class UserLogin(BaseModel):

    email: str
    password: str


# ==========================================
# USER RESPONSE
# ==========================================

class UserResponse(BaseModel):

    id: int
    username: str
    email: str
    is_admin: bool
    is_active: bool

    model_config = {
        "from_attributes": True
    }