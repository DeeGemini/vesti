from enum import Enum

from pydantic import BaseModel, ConfigDict


class Category(str, Enum):
    top = "top"
    bottom = "bottom"
    dress = "dress"
    outerwear = "outerwear"
    shoes = "shoes"
    accessory = "accessory"


class ClothingItemCreate(BaseModel):
    name: str
    category: Category
    color: str
    season: str = "all"
    image_path: str | None = None


class ClothingItemUpdate(BaseModel):
    name: str | None = None
    category: Category | None = None
    color: str | None = None
    season: str | None = None
    image_path: str | None = None


class ClothingItemRead(ClothingItemCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int