from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_lead_import():
    csv_content = """company_name,website,industry,description,employee_count,country
Acme AI,acme.ai,AI,Enterprise AI platform,120,USA
CloudNova,cloudnova.com,SaaS,Cloud infrastructure,85,USA
"""

    response = client.post(
        "/leads/import",
        files={
            "file": (
                "leads.csv",
                csv_content,
                "text/csv"
            )
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["total_received"] == 2
    assert data["accepted"] == 2
    assert data["duplicates"] == 0
    assert data["rejected"] == 0


def test_lead_import_rejects_non_csv():
    response = client.post(
        "/leads/import",
        files={
            "file": (
                "leads.txt",
                "some content",
                "text/plain"
            )
        }
    )

    assert response.status_code == 400


def test_lead_qualification():
    payload = {
        "leads": [
            {
                "company_name": "Acme AI",
                "website": "acme.ai",
                "industry": "AI",
                "description": "Enterprise AI automation platform",
                "employee_count": 120,
                "country": "USA"
            }
        ],
        "icp": {
            "industries": ["AI"],
            "min_employees": 50,
            "max_employees": 500,
            "countries": ["USA"],
            "keywords": ["automation"]
        }
    }

    response = client.post("/leads/qualify", json=payload)

    assert response.status_code == 200

    data = response.json()

    assert data["total_leads"] == 1
    assert data["qualified"] == 1
    assert data["results"][0]["score"] == 100


def test_lead_prioritization():
    payload = {
        "leads": [
            {
                "company_name": "Acme AI",
                "website": "acme.ai",
                "industry": "AI",
                "description": "Enterprise AI automation platform",
                "employee_count": 120,
                "country": "USA"
            },
            {
                "company_name": "CloudNova",
                "website": "cloudnova.com",
                "industry": "SaaS",
                "description": "Cloud infrastructure provider",
                "employee_count": 85,
                "country": "USA"
            }
        ],
        "icp": {
            "industries": ["AI", "SaaS"],
            "min_employees": 50,
            "max_employees": 500,
            "countries": ["USA"],
            "keywords": ["automation", "AI", "B2B"]
        }
    }

    response = client.post("/leads/prioritize", json=payload)

    assert response.status_code == 200

    data = response.json()

    assert data["total_leads"] == 2
    assert data["high_priority"] + \
        data["medium_priority"] + data["low_priority"] == 2

    # Results should be sorted by priority score
    scores = [
        lead["priority_score"]
        for lead in data["results"]
    ]

    assert scores == sorted(scores, reverse=True)


def test_personalized_outreach():
    payload = {
        "lead": {
            "company_name": "Acme AI",
            "website": "acme.ai",
            "industry": "AI",
            "description": "Enterprise AI automation platform for B2B businesses",
            "employee_count": 120,
            "country": "USA"
        },
        "product_description": (
            "Surface Labs provides AI agent teams that automate "
            "lead qualification, routing and follow-ups."
        ),
        "target_audience": "B2B SaaS founders",
        "tone": "professional"
    }

    response = client.post("/leads/personalize", json=payload)

    assert response.status_code == 200

    data = response.json()

    assert data["company_name"] == "Acme AI"
    assert "Acme AI" in data["subject"]
    assert "Acme AI" in data["email_body"]
    assert len(data["email_body"]) > 50
    assert data["personalization_reason"]
