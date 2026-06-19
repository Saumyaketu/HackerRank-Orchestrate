def validate_evidence(parsed_claim, image_analysis, evidence_df):

    issue_type = parsed_claim["issue_type"]
    claim_object = parsed_claim["claim_object"]

    matched_rules = evidence_df[
        (
            (evidence_df["claim_object"] == claim_object)
            |
            (evidence_df["claim_object"] == "all")
        )
    ]

    if not image_analysis["valid_image"]:
        return {
            "evidence_standard_met": False,
            "reason": "submitted images are invalid"
        }

    if len(image_analysis["risk_flags"]) > 0:
        return {
            "evidence_standard_met": False,
            "reason": "image quality issues detected"
        }

    if matched_rules.empty:
        return {
            "evidence_standard_met": False,
            "reason": "no evidence rule found"
        }

    return {
        "evidence_standard_met": True,
        "reason": f"minimum evidence available for {issue_type}"
    }