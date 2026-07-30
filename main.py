from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session

import models
import crud

from database import engine, get_db
from schemas import ClothCreate, ClothUpdate, ClothResponse

models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Clothing Store API")


@app.get("/")
def home():
    return {"message": "Welcome to Clothing Store API"}


@app.post("/clothes/", response_model=ClothResponse)
def create_cloth(cloth: ClothCreate, db: Session = Depends(get_db)):
    return crud.create_cloth(db, cloth)


@app.get("/clothes/", response_model=list[ClothResponse])
def get_clothes(skip: int = 0, limit: int = 10, db: Session = Depends(get_db)):
    return crud.get_clothes(db, skip, limit)


@app.get("/clothes/{cloth_id}", response_model=ClothResponse)
def get_cloth(cloth_id: int, db: Session = Depends(get_db)):
    cloth = crud.get_cloth(db, cloth_id)

    if not cloth:
        raise HTTPException(status_code=404, detail="Cloth not found")

    return cloth


@app.put("/clothes/{cloth_id}", response_model=ClothResponse)
def update_cloth(cloth_id: int, cloth: ClothUpdate, db: Session = Depends(get_db)):
    updated = crud.update_cloth(db, cloth_id, cloth)

    if not updated:
        raise HTTPException(status_code=404, detail="Cloth not found")

    return updated


@app.delete("/clothes/{cloth_id}")
def delete_cloth(cloth_id: int, db: Session = Depends(get_db)):
    deleted = crud.delete_cloth(db, cloth_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Cloth not found")

    return {"message": "Cloth deleted successfully"}