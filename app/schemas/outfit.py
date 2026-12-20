from pydantic import BaseModel

from app.schemas.clothing import ClothingItemRead


class OutfitRead(BaseModel):
    pieces: list[ClothingItemRead]