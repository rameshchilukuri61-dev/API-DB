from sqlalchemy import Column, Integer, String, Float
from database import Base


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

    def __repr__(self):
        return f"<Cloth(id={self.id}, name='{self.name}')>"

    