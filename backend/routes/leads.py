import csv
import io

from fastapi import APIRouter, UploadFile, File, HTTPException

from backend.models import (
    LeadImportResponse,
    LeadQualificationRequest,
    LeadQualificationResponse
)

from backend.models import OutreachRequest, OutreachResponse
from backend.services.outreach import generate_outreach

from backend.models import (
    LeadPrioritizationRequest,
    LeadPrioritizationResponse
)

from backend.services.prioritization import prioritize_lead

from backend.services.enrichment import (
    clean_lead,
    get_lead_key
)

from backend.services.qualification import qualify_lead


router = APIRouter(
    prefix="/leads",
    tags=["Leads"]
)


# -----------------------------------------
# 1. IMPORT LEADS FROM CSV
# -----------------------------------------

@router.post(
    "/import",
    response_model=LeadImportResponse
)
async def import_leads(file: UploadFile = File(...)):

    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(
            status_code=400,
            detail="Only CSV files are supported"
        )

    content = await file.read()

    if len(content) > 5 * 1024 * 1024:
        raise HTTPException(
            status_code=413,
            detail="File size exceeds 5 MB"
        )

    try:
        decoded = content.decode("utf-8-sig")
        reader = csv.DictReader(io.StringIO(decoded))

        required_columns = {"company_name"}

        if (
            not reader.fieldnames
            or not required_columns.issubset(set(reader.fieldnames))
        ):
            raise HTTPException(
                status_code=400,
                detail="CSV must contain a company_name column"
            )

        accepted_leads = []
        seen_keys = set()

        duplicates = 0
        rejected = 0
        total_received = 0

        for row in reader:
            total_received += 1

            try:
                lead = clean_lead(row)
                key = get_lead_key(lead)

                if key in seen_keys:
                    duplicates += 1
                    continue

                seen_keys.add(key)
                accepted_leads.append(lead)

            except (ValueError, TypeError):
                rejected += 1

        return LeadImportResponse(
            total_received=total_received,
            accepted=len(accepted_leads),
            duplicates=duplicates,
            rejected=rejected,
            leads=accepted_leads
        )

    except UnicodeDecodeError:
        raise HTTPException(
            status_code=400,
            detail="CSV must use UTF-8 encoding"
        )


# -----------------------------------------
# 2. QUALIFY LEADS AGAINST ICP
# -----------------------------------------

@router.post(
    "/qualify",
    response_model=LeadQualificationResponse
)
async def qualify_leads(request: LeadQualificationRequest):

    icp = request.icp

    # Ensure at least one ICP criterion is provided
    if not any([
        icp.industries,
        icp.min_employees is not None,
        icp.max_employees is not None,
        icp.countries,
        icp.keywords
    ]):
        raise HTTPException(
            status_code=400,
            detail="At least one ICP criterion is required"
        )

    # Validate employee range
    if (
        icp.min_employees is not None
        and icp.max_employees is not None
        and icp.min_employees > icp.max_employees
    ):
        raise HTTPException(
            status_code=400,
            detail="Minimum employees cannot exceed maximum employees"
        )

    # Process every lead
    results = [
        qualify_lead(lead, icp)
        for lead in request.leads
    ]

    # Calculate qualification statistics
    qualified = sum(
        result["status"] == "qualified"
        for result in results
    )

    needs_review = sum(
        result["status"] == "needs_review"
        for result in results
    )

    not_qualified = sum(
        result["status"] == "not_qualified"
        for result in results
    )

    return LeadQualificationResponse(
        total_leads=len(results),
        qualified=qualified,
        needs_review=needs_review,
        not_qualified=not_qualified,
        results=results
    )


# -----------------------------------------
# 3. PERSONALIZED OUTREACH GENERATION
# -----------------------------------------

@router.post(
    "/personalize",
    response_model=OutreachResponse
)
async def personalize_lead(request: OutreachRequest):

    try:
        result = generate_outreach(
            lead=request.lead,
            product_description=request.product_description,
            target_audience=request.target_audience,
            tone=request.tone
        )

        return result

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail="Outreach generation failed"
        )


@router.post(
    "/prioritize",
    response_model=LeadPrioritizationResponse
)
async def prioritize_leads(request: LeadPrioritizationRequest):

    icp = request.icp

    if not request.leads:
        raise HTTPException(
            status_code=400,
            detail="At least one lead is required"
        )

    if not any([
        icp.industries,
        icp.min_employees is not None,
        icp.max_employees is not None,
        icp.countries,
        icp.keywords
    ]):
        raise HTTPException(
            status_code=400,
            detail="At least one ICP criterion is required"
        )

    results = [
        prioritize_lead(lead, icp)
        for lead in request.leads
    ]

    results.sort(
        key=lambda lead: lead["priority_score"],
        reverse=True
    )

    return LeadPrioritizationResponse(
        total_leads=len(results),
        high_priority=sum(
            lead["priority"] == "high" for lead in results
        ),
        medium_priority=sum(
            lead["priority"] == "medium" for lead in results
        ),
        low_priority=sum(
            lead["priority"] == "low" for lead in results
        ),
        results=results
    )
