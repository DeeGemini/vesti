from datetime import date

from sqlalchemy import ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class WearLog(Base):
    __tablename__ = "wear_logs"

    id: Mapped[int] = mapped_column(primary_key=True)
    item_id: Mapped[int] = mapped_column(ForeignKey("clothing_items.id"))
    worn_on: Mapped[date] = mapped_column(default=date.today)