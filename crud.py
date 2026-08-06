import bcrypt
from sqlalchemy.orm import Session

import models
import schemas


# ==========================================
# CREATE CLOTH
# ==========================================

def create_cloth(db: Session, cloth: schemas.ClothCreate):

    new_cloth = models.Cloth(
        **cloth.model_dump()
    )

    db.add(new_cloth)
    db.commit()
    db.refresh(new_cloth)

    return new_cloth


# ==========================================
# GET ALL CLOTHES
# ==========================================

def get_clothes(db: Session, skip: int = 0, limit: int = 10):

    return (
        db.query(models.Cloth)
        .offset(skip)
        .limit(limit)
        .all()
    )


# ==========================================
# GET ONE CLOTH
# ==========================================

def get_cloth(db: Session, cloth_id: int):

    return (
        db.query(models.Cloth)
        .filter(models.Cloth.id == cloth_id)
        .first()
    )


# ==========================================
# UPDATE CLOTH
# ==========================================

def update_cloth(
    db: Session,
    cloth_id: int,
    cloth_data: schemas.ClothUpdate
):

    cloth = get_cloth(db, cloth_id)

    if not cloth:
        return None

    data = cloth_data.model_dump(exclude_unset=True)

    for key, value in data.items():
        setattr(cloth, key, value)

    db.commit()
    db.refresh(cloth)

    return cloth


# ==========================================
# DELETE CLOTH
# ==========================================

def delete_cloth(db: Session, cloth_id: int):

    cloth = get_cloth(db, cloth_id)

    if not cloth:
        return None

    db.delete(cloth)
    db.commit()

    return cloth


# ==========================================
# REGISTER USER
# ==========================================

def create_user(user: schemas.UserCreate, db: Session):

    # Check email already exists
    existing_user = (
        db.query(models.User)
        .filter(models.User.email == user.email)
        .first()
    )

    if existing_user:
        return {
            "error": "Email already registered"
        }

    # Convert password → hashed password
    hashed_password = bcrypt.hashpw(
        user.password.encode("utf-8"),
        bcrypt.gensalt()
    ).decode("utf-8")

    # Create user
    new_user = models.User(
        username=user.username,
        email=user.email,
        hashed_password=hashed_password,
        is_admin=user.is_admin,
        is_active=user.is_active
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


# ==========================================
# LOGIN USER
# ==========================================

def login_user(user: schemas.UserLogin, db: Session):

    # Find user by email
    user_exist = (
        db.query(models.User)
        .filter(models.User.email == user.email)
        .first()
    )

    if not user_exist:
        return {
            "error": "User not found"
        }

    # Check password
    password_correct = bcrypt.checkpw(
        user.password.encode("utf-8"),
        user_exist.hashed_password.encode("utf-8")
    )

    if not password_correct:
        return {
            "error": "Incorrect password"
        }

    # Check account active
    if not user_exist.is_active:
        return {
            "error": "Account is inactive"
        }

    # Check admin
    if user_exist.is_admin:

        clothes = get_clothes(db)

        return {
            "message": "Admin login successful",
            "is_admin": True,
            "clothes": clothes
        }

    # Normal user
    return {
        "message": "User login successful",
        "is_admin": False
    }