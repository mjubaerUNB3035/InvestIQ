from sqlalchemy import Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from Data.storage.database import Base


class Quote(Base):
    __tablename__ = "quotes"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    security_id: Mapped[int] = mapped_column(
        ForeignKey("securities.id"),
        nullable=False,
        index=True,
    )

    price: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    open_price: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    high_price: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    low_price: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    volume: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )