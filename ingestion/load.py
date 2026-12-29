from sqlalchemy.dialects.postgresql import insert

from database.db import SessionLocal
from ingestion.sec import download_company_facts, parse_facts
from models.models import Company, Fact

COMPANIES = {"GS": 886982}


def load_company(ticker: str, cik: int) -> int:
    """Save one company's figures and return how many were new."""
    data = download_company_facts(cik)
    rows = parse_facts(data)

    with SessionLocal.begin() as session:
        session.execute(
            insert(Company)
            .values(cik=cik, ticker=ticker, name=data["entityName"])
            .on_conflict_do_nothing()
        )
        new_ids = session.scalars(
            insert(Fact).values(rows).on_conflict_do_nothing().returning(Fact.id)
        ).all()

    return len(new_ids)uv run python -m ingestion.load
uv run python -m ingestion.load


if __name__ == "__main__":
    for ticker, cik in COMPANIES.items():
        print(f"{ticker}: {load_company(ticker, cik)} new facts")