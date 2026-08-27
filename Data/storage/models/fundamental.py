from sqlalchemy import Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column

from Data.storage.database import Base


class Fundamental(Base):
    __tablename__ = "fundamentals"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        autoincrement=True,
    )

    security_id: Mapped[int] = mapped_column(
        ForeignKey("securities.id"),
        nullable=False,
        index=True,
    )

    market_cap: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    pe_ratio: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    eps: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    revenue: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    profit_margin: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    return_on_equity: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    debt_to_equity: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )

    dividend_yield: Mapped[float | None] = mapped_column(
        Float,
        nullable=True,
    )