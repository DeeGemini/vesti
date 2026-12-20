from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.clothing import ClothingItem
from app.schemas.clothing import (
    ClothingItemCreate,
    ClothingItemRead,
    ClothingItemUpdate,
)

router = APIRouter(prefix="/wardrobe", tags=["Wardrobe"])

@router.post("/", response_model=ClothingItemRead, status_code=201)
def add_item(item:ClothingItemCreate, db: Session = Depends(get_db)):
    new_item = ClothingItem(**item.model_dump())
    db.add(new_item)
    db.commit()
    db.refresh(new_item)
    return new_item

@router.get("/", response_model=list[ClothingItemRead])
def list_items(db: Session = Depends(get_db)):
    return db.scalars(select(ClothingItem)).all()

@router.get("/{item_id}", response_model=ClothingItemRead)
def get_item(item_id: int, db: Session = Depends(get_db)):
    item = db.get(ClothingItem, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    return item

@router.patch("/{item_id}", response_model=ClothingItemRead)
def update_item(item_id: int, item_update: ClothingItemUpdate, db: Session = Depends(get_db)):
    item = db.get(ClothingItem, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    for field, value in item_update.model_dump(exclude_unset=True).items():
        setattr(item, field, value)
    db.commit()
    db.refresh(item)
    return item

@router.delete("/{item_id}", status_code=204)
def delete_item(item_id: int, db: Session = Depends(get_db)):
    item = db.get(ClothingItem, item_id)
    if not item:
        raise HTTPException(status_code=404, detail="Item not found")
    db.delete(item)
    db.commit()
    return None

