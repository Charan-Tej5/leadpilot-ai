from pydantic import BaseModel, Field
from typing import Optional


# -----------------------------------------
# 1. LEAD MODEL
# -----------------------------------------

class Lead(BaseModel):
    company_name: str
    website: Optional[str] = None
    industry: Optional[str] = None
    description: Optional[str] = None
    employee_count: Optional[int] = Field(default=None, ge=0)
    country: Optional[str] = None


# -----------------------------------------
# 2. CSV IMPORT RESPONSE
# -----------------------------------------

class LeadImportResponse(BaseModel):
    total_received: int
    accepted: int
    duplicates: int
    rejected: int
    leads: list[Lead]


# -----------------------------------------
# 3. IDEAL CUSTOMER PROFILE
# -----------------------------------------

class ICP(BaseModel):
    industries: list[str] = Field(default_factory=list)
    min_employees: Optional[int] = None
    max_employees: Optional[int] = None
    countries: list[str] = Field(default_factory=list)
    keywords: list[str] = Field(default_factory=list)


# -----------------------------------------
# 4. QUALIFICATION REQUEST
# -----------------------------------------

class LeadQualificationRequest(BaseModel):
    leads: list[Lead]
    icp: ICP


# -----------------------------------------
# 5. QUALIFIED LEAD RESPONSE
# -----------------------------------------

class QualifiedLead(BaseModel):
    company_name: str
    score: int
    status: str
    matched_criteria: list[str]
    unmatched_criteria: list[str]
    explanation: str


# -----------------------------------------
# 6. QUALIFICATION SUMMARY
# -----------------------------------------

class LeadQualificationResponse(BaseModel):
    total_leads: int
    qualified: int
    needs_review: int
    not_qualified: int
    results: list[QualifiedLead]


# -----------------------------------------
# 7. OUTREACH REQUEST
# -----------------------------------------

class OutreachRequest(BaseModel):
    lead: Lead
    product_description: str
    target_audience: str
    tone: str = "professional"


# -----------------------------------------
# 8. OUTREACH RESPONSE
# -----------------------------------------

class OutreachResponse(BaseModel):
    company_name: str
    subject: str
    email_body: str
    personalization_reason: str


class LeadPrioritizationRequest(BaseModel):
    leads: list[Lead]
    icp: ICP


class PrioritizedLead(BaseModel):
    company_name: str
    priority_score: int
    priority: str
    score_breakdown: dict[str, int]


class LeadPrioritizationResponse(BaseModel):
    total_leads: int
    high_priority: int
    medium_priority: int
    low_priority: int
    results: list[PrioritizedLead]
