from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from Data.storage.database import Base

class Security(Base):
    __tablename__= "securities"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)

    symbol: Mapped[str] = mapped_column(String(20), unique=True, nullable=False, index=True)

    company_name: Mapped[str] = mapped_column(String(255), nullable=True)

    exchange: Mapped[str] = mapped_column(String(255), nullable=True)

    sector: Mapped[str] = mapped_column(String(255), nullable=True)


    industry: Mapped[str] = mapped_column(String(255), nullable=True)
