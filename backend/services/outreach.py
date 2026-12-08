from backend.models import Lead, OutreachResponse


# Industry-specific personalization rules

INDUSTRY_ANGLES = {
    "ai": {
        "problem": "scaling AI-driven operations",
        "solution": "automating repetitive business workflows"
    },
    "saas": {
        "problem": "managing growing customer acquisition operations",
        "solution": "streamlining lead qualification and follow-ups"
    },
    "fintech": {
        "problem": "handling operational workflows efficiently",
        "solution": "automating repetitive review and customer workflows"
    },
    "analytics": {
        "problem": "turning growing volumes of data into useful decisions",
        "solution": "automating data-driven business operations"
    },
    "e-commerce": {
        "problem": "managing growing customer and sales operations",
        "solution": "automating customer engagement and follow-ups"
    }
}


def generate_outreach(
    lead: Lead,
    product_description: str,
    target_audience: str,
    tone: str
) -> OutreachResponse:

    company = lead.company_name
    industry = (lead.industry or "").strip()
    industry_display = industry.upper() if industry.lower() == "ai" else industry.title()
    description = (lead.description or "").strip()

    # Select industry-specific messaging angle
    angle = INDUSTRY_ANGLES.get(
        industry,
        {
            "problem": "improving operational efficiency",
            "solution": "automating repetitive business workflows"
        }
    )

    # Build company introduction using available data
    if description:
        company_context = (
            f"I noticed that {company} works in "
            f"{industry or 'the business technology space'} "
            f"and focuses on {description.rstrip('.')}."
        )
    else:
        company_context = (
            f"I came across {company} and wanted to reach out."
        )

    # Generate subject
    subject = (
        f"Helping {company} streamline business operations"
    )

    # Generate email body
    email_body = f"""
Hi,

{company_context}

As companies grow, {angle["problem"]} can become
increasingly challenging.

{product_description}

I thought this could be relevant to {company},
particularly around {angle["solution"]}.

Would you be open to a quick conversation to
explore whether this could be useful?

Best,
Surface Labs
""".strip()

    # Explain why this email was generated
    personalization_reason = (
        f"The email references {company}'s "
        f"{industry_display if industry_display else 'available company profile'} "
        f"and uses an outreach angle focused on "
        f"{angle['solution']}."
    )

    return OutreachResponse(
        company_name=company,
        subject=subject,
        email_body=email_body,
        personalization_reason=personalization_reason
    )
