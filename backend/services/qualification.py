from backend.models import Lead, ICP


def qualify_lead(lead: Lead, icp: ICP) -> dict:

    score = 0
    total_weight = 0

    matched = []
    unmatched = []

    # 1. Industry match: 30 points
    if icp.industries:
        total_weight += 30

        if lead.industry and any(
            lead.industry.lower() == industry.lower()
            for industry in icp.industries
        ):
            score += 30
            matched.append("Industry matches ICP")
        else:
            unmatched.append("Industry does not match ICP or is missing")

    # 2. Employee count: 25 points
    if icp.min_employees is not None or icp.max_employees is not None:
        total_weight += 25

        employee_match = (
            lead.employee_count is not None
            and (icp.min_employees is None
                 or lead.employee_count >= icp.min_employees)
            and (icp.max_employees is None
                 or lead.employee_count <= icp.max_employees)
        )

        if employee_match:
            score += 25
            matched.append("Company size matches ICP")
        else:
            unmatched.append("Company size does not match ICP or is missing")

    # 3. Country match: 15 points
    if icp.countries:
        total_weight += 15

        if lead.country and any(
            lead.country.lower() == country.lower()
            for country in icp.countries
        ):
            score += 15
            matched.append("Country matches ICP")
        else:
            unmatched.append("Country does not match ICP or is missing")

    # 4. Description keyword match: 30 points
    if icp.keywords:
        total_weight += 30

        description = (
            f"{lead.company_name} {lead.description or ''}"
        ).lower()

        found_keywords = [
            keyword for keyword in icp.keywords
            if keyword.lower() in description
        ]

        if found_keywords:
            keyword_score = round(
                30 * len(found_keywords) / len(icp.keywords)
            )
            score += keyword_score
            matched.append(
                "Matching keywords: " + ", ".join(found_keywords)
            )

        if len(found_keywords) < len(icp.keywords):
            missing = [
                keyword for keyword in icp.keywords
                if keyword.lower() not in description
            ]
            unmatched.append(
                "Missing keywords: " + ", ".join(missing)
            )

    # Normalize score based on configured ICP criteria
    final_score = (
        round((score / total_weight) * 100)
        if total_weight > 0 else 0
    )

    if final_score >= 70:
        status = "qualified"
    elif final_score >= 45:
        status = "needs_review"
    else:
        status = "not_qualified"

    explanation = (
        f"{lead.company_name} scored {final_score}/100. "
        f"{len(matched)} matching criteria and "
        f"{len(unmatched)} unmatched criteria."
    )

    return {
        "company_name": lead.company_name,
        "score": final_score,
        "status": status,
        "matched_criteria": matched,
        "unmatched_criteria": unmatched,
        "explanation": explanation
    }
