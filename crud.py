from sqlalchemy.orm import Session
from models import Cloth
from schemas import ClothCreate, ClothUpdate


def create_cloth(db: Session, cloth: ClothCreate):
    new_cloth = Cloth(**cloth.model_dump())
    db.add(new_cloth)
    db.commit()
    db.refresh(new_cloth)
    return new_cloth


def get_clothes(db: Session, skip=0, limit=10):
    return db.query(Cloth).offset(skip).limit(limit).all()


def get_cloth(db: Session, cloth_id: int):
    return db.query(Cloth).filter(Cloth.id == cloth_id).first()


def update_cloth(db: Session, cloth_id: int, cloth_data: ClothUpdate):
    cloth = get_cloth(db, cloth_id)

    if not cloth:
        return None

    for key, value in cloth_data.model_dump(exclude_unset=True).items():
        setattr(cloth, key, value)

    db.commit()
    db.refresh(cloth)

    return cloth


def delete_cloth(db: Session, cloth_id: int):
    cloth = get_cloth(db, cloth_id)

    if not cloth:
        return None

    db.delete(cloth)
    db.commit()

    return cloth