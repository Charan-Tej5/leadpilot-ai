# leadpilot-ai
LeadPilot — B2B Lead Qualification & GTM Automation

LeadPilot is a FastAPI-based platform that streamlines B2B lead qualification, prioritization, and personalized outbound outreach.

It helps sales teams process company leads, identify prospects matching their Ideal Customer Profile (ICP), rank opportunities, and generate tailored outreach emails.

Features

- CSV Lead Ingestion: Import company records, clean data, validate fields, and detect duplicates.
- ICP-Based Qualification: Evaluate leads against industry, company size, location, and keyword criteria.
- Lead Prioritization: Assign scores out of 100 and categorize prospects by priority.
- Personalized Outreach: Generate company-specific outbound emails using industry and company information.
- REST API: Expose functionality through FastAPI endpoints.
- Automated Testing: Validate core API functionality using pytest.

Architecture

CSV Lead Data
     |
     v
Lead Ingestion & Cleaning
     |
     v
Duplicate Detection
     |
     v
ICP Qualification
     |
     v
Lead Prioritization
     |
     v
Personalized Outreach
     |
     v
API Response

Tech Stack

- Python
- FastAPI
- Pydantic
- Pandas
- Pytest
- HTTPX

API Endpoints

Method| Endpoint| Description
GET| "/"| API welcome route
GET| "/health"| Health check
POST| "/leads/import"| Import and clean CSV leads
POST| "/leads/qualify"| Evaluate leads against an ICP
POST| "/leads/prioritize"| Rank leads by priority
POST| "/leads/personalize"| Generate personalized outreach

Interactive API documentation is available at "/docs" when the server is running.

Getting Started

1. Clone the repository

git clone https://github.com/Charan-Tej5/leadpilot-ai.git
cd leadpilot-ai

2. Create a virtual environment

python3 -m venv myenv
source myenv/bin/activate

3. Install dependencies

pip install -r requirements.txt

4. Start the server

uvicorn backend.main:app --reload

Open "http://127.0.0.1:8000/docs" to explore the API.

Run Tests

python -m pytest -v

Current Scope

LeadPilot currently uses deterministic, rule-based qualification, scoring, and outreach generation. Automated external company enrichment and LLM-powered personalization are potential future extensions.

Author

Charan Tej A
Computer Science Engineering | AI & Machine Learning
