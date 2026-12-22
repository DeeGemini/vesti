from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.clothing import ClothingItem
from app.models.wear_log import WearLog
from app.schemas.outfit import OutfitRead, WearRequest
from app.services.outfit_engine import generate_outfits

router = APIRouter(prefix="/outfits", tags=["Outfits"])


@router.get("/generate", response_model=list[OutfitRead])
def generate(season: str | None = None, limit: int = 5, db: Session = Depends(get_db)):
    items = db.scalars(select(ClothingItem)).all()

    rows = db.execute(
        select(WearLog.item_id, func.max(WearLog.worn_on))
        .group_by(WearLog.item_id)).all()
    last_worn = {item_id: worn_on for item_id, worn_on in rows}

    outfits = generate_outfits(items, season=season, limit=limit, last_worn=last_worn)
    return [{"pieces": outfit} for outfit in outfits]

@router.post("/wear", status_code=201)
def log_wear(request: WearRequest, db: Session = Depends(get_db)):
    for item_id in request.item_ids:
        if db.get(ClothingItem, item_id) is None:
            raise HTTPException(status_code=404, detail=f"Item {item_id} not found")
    for item_id in request.item_ids:
        db.add(WearLog(item_id=item_id))
    db.commit()
    return {"logged": request.item_ids}