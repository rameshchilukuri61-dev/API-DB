from sqlalchemy import Column, Integer, String, Float, Boolean
from database import Base


# ==========================================
# CLOTH TABLE
# ==========================================

class Cloth(Base):
    __tablename__ = "clothes"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    brand = Column(String(100), nullable=False)
    category = Column(String(50), nullable=False)
    size = Column(String(20), nullable=False)
    color = Column(String(30), nullable=False)
    price = Column(Float, nullable=False)
    quantity = Column(Integer, nullable=False)


# ==========================================
# USER TABLE
# ==========================================

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)

    username = Column(
        String(100),
        nullable=False
    )

    email = Column(
        String(100),
        unique=True,
        nullable=False
    )

    hashed_password = Column(
        String(300),
        nullable=False
    )

    is_admin = Column(
        Boolean,
        nullable=False,
        default=False
    )

    is_active = Column(
        Boolean,
        nullable=False,
        default=True
    )