from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base

class ClothingItem(Base):
    __tablename__ = "clothing_items"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100))
    category: Mapped[str] = mapped_column(String(50))
    color: Mapped[str] = mapped_column(String(50))
    season: Mapped[str] = mapped_column(String(50), default="all")
    image_path: Mapped[str | None] = mapped_column(String(255), default=None)
    