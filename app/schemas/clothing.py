from pydantic import BaseModel, ConfigDict

class ClothingItemCreate(BaseModel):
    name: str
    category: str
    color : str
    season: str = "all"
    image_path: str | None = None

class ClothingItemUpdate(BaseModel):
    name: str | None = None
    category: str | None = None
    color : str | None = None
    season: str | None = None
    image_path: str | None = None

class ClothingItemRead(ClothingItemCreate):
    model_config = ConfigDict(from_attributes=True)

    id: int