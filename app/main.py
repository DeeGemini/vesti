from fastapi import FastAPI

from app.database import Base, engine
from app.models.clothing import ClothingItem #noqa: F401
from app.routes import wardrobe, outfits
from app.models.wear_log import WearLog # noqa: F401

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Vesti")
app.include_router(wardrobe.router)
app.include_router(outfits.router)

@app.get("/")
def home():
    return {"message": "Welcome to Vesti! You don't need more clothes, just a new view of what you own."}
