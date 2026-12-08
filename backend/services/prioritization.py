from backend.models import Lead, ICP
from backend.services.qualification import qualify_lead


def prioritize_lead(lead: Lead, icp: ICP) -> dict:
    # Get the existing ICP qualification score
    qualification = qualify_lead(lead, icp)
    qualification_score = qualification["score"]

    # 1. ICP qualification: 40 points
    icp_points = qualification_score * 0.40

    # 2. Company size: 20 points
    size_points = 0
    if lead.employee_count is not None:
        if lead.employee_count >= 1000:
            size_points = 20
        elif lead.employee_count >= 200:
            size_points = 17
        elif lead.employee_count >= 50:
            size_points = 14
        elif lead.employee_count >= 10:
            size_points = 10
        else:
            size_points = 5

    # 3. Industry relevance: 15 points
    industry_points = 0
    if lead.industry and icp.industries:
        if any(
            lead.industry.lower() == industry.lower()
            for industry in icp.industries
        ):
            industry_points = 15

    # 4. Keyword relevance: 15 points
    keyword_points = 0
    if icp.keywords:
        text = (
            f"{lead.company_name} {lead.description or ''}"
        ).lower()

        matched_keywords = [
            keyword for keyword in icp.keywords
            if keyword.lower() in text
        ]

        keyword_points = round(
            15 * len(matched_keywords) / len(icp.keywords)
        )

    # 5. Data completeness: 10 points
    fields = [
        lead.website,
        lead.industry,
        lead.description,
        lead.employee_count,
        lead.country
    ]

    completed_fields = sum(
        value is not None and value != ""
        for value in fields
    )

    data_points = round(
        10 * completed_fields / len(fields)
    )

    # Final score
    total_score = round(
        icp_points
        + size_points
        + industry_points
        + keyword_points
        + data_points
    )

    if total_score >= 75:
        priority = "high"
    elif total_score >= 45:
        priority = "medium"
    else:
        priority = "low"

    return {
        "company_name": lead.company_name,
        "priority_score": total_score,
        "priority": priority,
        "score_breakdown": {
            "icp_match": round(icp_points),
            "company_size": size_points,
            "industry_relevance": industry_points,
            "keyword_relevance": keyword_points,
            "data_completeness": data_points
        }
    }
