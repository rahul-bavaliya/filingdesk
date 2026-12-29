import httpx

from core.config import Settings

FACTS_URL = "https://data.sec.gov/api/xbrl/companyfacts/CIK{cik:010d}.json"

METRICS = [
    "RevenuesNetOfInterestExpense",
    "InterestIncomeExpenseNet",
    "NoninterestExpense",
    "NetIncomeLoss",
    "Assets",
    "StockholdersEquity",
]


def download_company_facts(cik: int) -> dict:
    """Download every reported figure for one company."""
    headers = {"User-Agent": Settings().sec_user_agent}
    response = httpx.get(FACTS_URL.format(cik=cik), headers=headers, timeout=30)
    response.raise_for_status()
    return response.json()


def parse_facts(data: dict) -> list[dict]:
    """Turn the SEC's nested JSON into one flat row per figure."""
    rows = []
    for metric in METRICS:
        units = data["facts"]["us-gaap"].get(metric, {}).get("units", {})
        for unit, items in units.items():
            for item in items:
                rows.append(
                    {
                        "cik": data["cik"],
                        "metric": metric,
                        "unit": unit,
                        "period_start": item.get("start"),
                        "period_end": item["end"],
                        "value": item["val"],
                        "form": item["form"],
                        "filed": item["filed"],
                        "accession": item["accn"],
                    }
                )
    return rows
