from datetime import date

from sqlalchemy import Date, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from Data.storage.database import Base


class HistoricalPrice(Base):
    __tablename__ = "historical_prices"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    security_id: Mapped[int] = mapped_column(
        ForeignKey("securities.id"),
        nullable=False,
        index=True,
    )

    trading_date: Mapped[date] = mapped_column(
        Date,
        nullable=False,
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

    close_price: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    adjusted_close: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    volume: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )