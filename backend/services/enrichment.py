import re
from typing import Optional
from urllib.parse import urlparse


def normalize_company_name(name: str) -> str:
    return " ".join(name.strip().lower().split())


def normalize_website(website: Optional[str]) -> Optional[str]:
    if not website or not website.strip():
        return None

    website = website.strip().lower()

    if not website.startswith(("http://", "https://")):
        website = "https://" + website

    parsed = urlparse(website)

    if not parsed.hostname:
        return None

    hostname = parsed.hostname.removeprefix("www.")

    return hostname


def clean_lead(row: dict) -> dict:
    company_name = (row.get("company_name") or "").strip()

    if not company_name:
        raise ValueError("Company name is required")

    website = normalize_website(row.get("website"))

    employee_count = row.get("employee_count")
    if employee_count:
        employee_count = int(employee_count)
        if employee_count < 0:
            raise ValueError("Employee count cannot be negative")
    else:
        employee_count = None

    return {
        "company_name": company_name,
        "website": website,
        "industry": (row.get("industry") or "").strip() or None,
        "description": (row.get("description") or "").strip() or None,
        "employee_count": employee_count,
        "country": (row.get("country") or "").strip() or None
    }


def get_lead_key(lead: dict) -> str:
    return (
        lead["website"]
        or normalize_company_name(lead["company_name"])
    )
