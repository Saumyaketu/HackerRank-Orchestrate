def make_decision(row,
                  parsed_claim,
                  image_analysis,
                  risk_analysis,
                  evidence_check):

    return {
        "user_id": row["user_id"],
        "image_paths": row["image_paths"],
        "user_claim": row["user_claim"],
        "claim_object": row["claim_object"],

        "evidence_standard_met":
            evidence_check["evidence_standard_met"],

        "evidence_standard_met_reason":
            evidence_check["reason"],

        "risk_flags": "none",

        "issue_type":
            parsed_claim["issue_type"],

        "object_part":
            parsed_claim["object_part"],

        "claim_status": "not_enough_information",

        "claim_status_justification":
            "initial placeholder",

        "supporting_image_ids": "none",

        "valid_image":
            image_analysis["valid_image"],

        "severity":
            image_analysis["severity"]
    }