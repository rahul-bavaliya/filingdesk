from datetime import date
from decimal import Decimal

from sqlalchemy import BigInteger, ForeignKey, Identity, UniqueConstraint
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


class Base(DeclarativeBase):
    pass


class Company(Base):
    __tablename__ = "companies"

    cik: Mapped[int] = mapped_column(primary_key=True, autoincrement=False)
    ticker: Mapped[str] = mapped_column(unique=True)
    name: Mapped[str]

    facts: Mapped[list["Fact"]] = relationship(back_populates="company")


class Fact(Base):
    __tablename__ = "facts"
    __table_args__ = (
        UniqueConstraint(
            "cik",
            "metric",
            "unit",
            "period_start",
            "period_end",
            "accession",
            name="uq_facts_identity",
            postgresql_nulls_not_distinct=True,
        ),
    )

    id: Mapped[int] = mapped_column(BigInteger, Identity(always=True), primary_key=True)
    cik: Mapped[int] = mapped_column(ForeignKey("companies.cik"))
    metric: Mapped[str]
    unit: Mapped[str]
    period_start: Mapped[date | None]
    period_end: Mapped[date]
    value: Mapped[Decimal]
    form: Mapped[str]
    filed: Mapped[date]
    accession: Mapped[str]

    company: Mapped[Company] = relationship(back_populates="facts")