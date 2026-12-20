from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.clothing import ClothingItem
from app.schemas.outfit import OutfitRead
from app.services.outfit_engine import generate_outfits

router = APIRouter(prefix="/outfits", tags=["Outfits"])


@router.get("/generate", response_model=list[OutfitRead])
def generate(season: str | None = None, limit: int = 5, db: Session = Depends(get_db)):
    items = db.scalars(select(ClothingItem)).all()
    outfits = generate_outfits(items, season=season, limit=limit)
    return [{"pieces": outfit} for outfit in outfits]