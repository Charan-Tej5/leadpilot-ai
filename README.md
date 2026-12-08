# LeadPilot — B2B Lead Qualification & GTM Automation

LeadPilot is a FastAPI-based platform that streamlines B2B lead qualification, prioritization, and personalized outbound outreach.

It helps sales teams process company leads, identify prospects matching their Ideal Customer Profile (ICP), rank opportunities, and generate tailored outreach emails.

## Features

- **CSV Lead Ingestion**: Import company records, clean data, validate fields, and detect duplicates.
- **ICP-Based Qualification**: Evaluate leads against industry, company size, location, and keyword criteria.
- **Lead Prioritization**: Assign scores out of 100 and categorize prospects into high, medium, and low priority.
- **Personalized Outreach**: Generate company-specific outbound emails using industry and company information.
- **REST API**: Expose functionality through FastAPI endpoints.
- **Automated Testing**: Validate core API functionality using pytest.

## Architecture

```mermaid
flowchart TD
    A["CSV Lead Data"] --> B["FastAPI Lead Ingestion"]
    B --> C["Data Cleaning & Validation"]
    C --> D["Duplicate Detection"]
    D --> E["ICP Qualification Engine"]
    E --> F["Lead Prioritization Engine"]
    F --> G["Personalized Outreach Generator"]
    G --> H["Structured API Response"]
```

## Tech Stack

- Python
- FastAPI
- Pydantic
- Pandas
- Pytest
- HTTPX

## Project Structure

```text
leadpilot-ai/
│
├── backend/
│   ├── main.py
│   ├── models.py
│   ├── routes/
│   │   └── leads.py
│   └── services/
│       ├── enrichment.py
│       ├── qualification.py
│       ├── prioritization.py
│       └── outreach.py
│
├── data/
│   └── sample_leads.csv
│
├── tests/
│   └── test_api.py
│
├── docs/
│   └── architecture.md
│
├── requirements.txt
├── .gitignore
└── README.md
```

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| **GET** | `/` | API welcome route |
| **GET** | `/health` | Health check |
| **POST** | `/leads/import` | Import, clean, and deduplicate CSV leads |
| **POST** | `/leads/qualify` | Evaluate leads against an ICP |
| **POST** | `/leads/prioritize` | Score and rank leads |
| **POST** | `/leads/personalize` | Generate personalized outreach emails |

Interactive API documentation is available at: [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/Charan-Tej5/leadpilot-ai.git
cd leadpilot-ai
```

### 2. Create a virtual environment
```bash
python3 -m venv myenv
source myenv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Start the server
```bash
uvicorn backend.main:app --reload
```

Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) to explore the API.

## Example API Usage

Make sure the FastAPI server is running before executing these requests.

### 1. Import leads
```bash
curl -X POST "http://127.0.0.1:8000/leads/import" \
  -F "file=@data/sample_leads.csv"
```

### 2. Qualify leads
```bash
curl -X POST "http://127.0.0.1:8000/leads/qualify" \
  -H "Content-Type: application/json" \
  -d '{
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
  }'
```

### 3. Prioritize leads
```bash
curl -X POST "http://127.0.0.1:8000/leads/prioritize" \
  -H "Content-Type: application/json" \
  -d '{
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
  }'
```

### 4. Generate personalized outreach
```bash
curl -X POST "http://127.0.0.1:8000/leads/personalize" \
  -H "Content-Type: application/json" \
  -d '{
    "lead": {
      "company_name": "Acme AI",
      "website": "acme.ai",
      "industry": "AI",
      "description": "Enterprise AI automation platform",
      "employee_count": 120,
      "country": "USA"
    },
    "product_description": "AI agents for lead qualification and follow-ups",
    "target_audience": "B2B SaaS founders",
    "tone": "professional"
  }'
```

## Automated Testing

LeadPilot includes automated API tests using `pytest` and FastAPI `TestClient`.

Run the test suite:
```bash
python -m pytest -v
```

Current test coverage includes:
- API health checks
- CSV lead ingestion
- Invalid file rejection
- ICP-based lead qualification
- Lead prioritization and ranking
- Personalized outreach generation

*Latest test result: 7 tests passed.*

## Current Scope & Future Improvements

The current implementation uses deterministic, rule-based qualification, scoring, and outreach generation.

Potential future improvements:
- Automated company website enrichment
- LLM-powered outreach personalization
- External company data integrations
- Interactive sales dashboard
- Automated outreach workflows

## Author

**Charan Tej A**  
Computer Science Engineering | AI & Machine Learning
