from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import schemas
import crud

from database import engine, get_db


# Create database tables
models.Base.metadata.create_all(bind=engine)


app = FastAPI(title="Clothing Store API")


# ==========================================
# HOME
# ==========================================

@app.get("/")
def home():
    return {
        "message": "Welcome to Clothing Store API"
    }


# ==========================================
# REGISTER USER
# ==========================================

@app.post("/register_user")
def register_user(
    user: schemas.UserCreate,
    db: Session = Depends(get_db)
):
    return crud.create_user(user, db)


# ==========================================
# LOGIN USER
# ==========================================

@app.post("/login")
def login_user(
    user: schemas.UserLogin,
    db: Session = Depends(get_db)
):
    return crud.login_user(user, db)


# ==========================================
# CREATE CLOTH
# ==========================================

@app.post("/clothes/", response_model=schemas.ClothResponse)
def create_cloth(
    cloth: schemas.ClothCreate,
    db: Session = Depends(get_db)
):
    return crud.create_cloth(db, cloth)


# ==========================================
# GET ALL CLOTHES
# ==========================================

@app.get("/clothes/", response_model=list[schemas.ClothResponse])
def get_clothes(
    skip: int = 0,
    limit: int = 10,
    db: Session = Depends(get_db)
):
    return crud.get_clothes(db, skip, limit)


# ==========================================
# GET ONE CLOTH
# ==========================================

@app.get("/clothes/{cloth_id}", response_model=schemas.ClothResponse)
def get_cloth(
    cloth_id: int,
    db: Session = Depends(get_db)
):

    cloth = crud.get_cloth(db, cloth_id)

    if not cloth:
        raise HTTPException(
            status_code=404,
            detail="Cloth not found"
        )

    return cloth


# ==========================================
# UPDATE CLOTH
# ==========================================

@app.put("/clothes/{cloth_id}", response_model=schemas.ClothResponse)
def update_cloth(
    cloth_id: int,
    cloth: schemas.ClothUpdate,
    db: Session = Depends(get_db)
):

    updated = crud.update_cloth(
        db,
        cloth_id,
        cloth
    )

    if not updated:
        raise HTTPException(
            status_code=404,
            detail="Cloth not found"
        )

    return updated


# ==========================================
# DELETE CLOTH
# ==========================================

@app.delete("/clothes/{cloth_id}")
def delete_cloth(
    cloth_id: int,
    db: Session = Depends(get_db)
):

    deleted = crud.delete_cloth(
        db,
        cloth_id
    )

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="Cloth not found"
        )

    return {
        "message": "Cloth deleted successfully"
    }