def make_decision(row,
                  parsed_claim,
                  image_analysis,
                  risk_analysis,
                  evidence_check):

    all_risk_flags = []

    all_risk_flags.extend(
        image_analysis["risk_flags"]
    )

    all_risk_flags.extend(
        risk_analysis["risk_flags"]
    )

    if len(all_risk_flags) == 0:
        risk_flags = "none"
    else:
        risk_flags = ";".join(
            list(set(all_risk_flags))
        )

    # ---------- decision logic ----------

    if not image_analysis["valid_image"]:

        claim_status = "not_enough_information"

        justification = (
            "submitted image could not be validated"
        )


    elif "damage_not_visible" in image_analysis["risk_flags"]:

        claim_status = "contradicted"

        justification = (
            "claimed damage is not visually detectable in submitted images"
        )


    elif not evidence_check["evidence_standard_met"]:

        claim_status = "not_enough_information"

        justification = (
            evidence_check["reason"]
        )


    elif image_analysis["damage_visible"]:

        claim_status = "supported"

        justification = (
            "visible damage patterns detected in submitted images"
        )


    else:

        claim_status = "not_enough_information"

        justification = (
            "insufficient visual evidence for claim verification"
        )

    # -----------------------------------

    supporting_ids = image_analysis[
        "supporting_image_ids"
    ]

    if len(supporting_ids) == 0:
        supporting_ids = "none"
    else:
        supporting_ids = ";".join(
            supporting_ids
        )

    return {
        "user_id": row["user_id"],

        "image_paths": row["image_paths"],

        "user_claim": row["user_claim"],

        "claim_object": row["claim_object"],

        "evidence_standard_met":
            evidence_check["evidence_standard_met"],

        "evidence_standard_met_reason":
            evidence_check["reason"],

        "risk_flags":
            risk_flags,

        "issue_type":
            parsed_claim["issue_type"],

        "object_part":
            parsed_claim["object_part"],

        "claim_status":
            claim_status,

        "claim_status_justification":
            justification,

        "supporting_image_ids":
            supporting_ids,

        "valid_image":
            image_analysis["valid_image"],

        "severity":
            image_analysis["severity"]
    }