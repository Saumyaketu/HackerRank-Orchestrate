import pandas as pd
from tqdm import tqdm

from claim_parser import parse_claim
from image_analyzer import analyze_images
from risk_analyzer import analyze_user_history
from evidence_validator import validate_evidence
from decision_engine import make_decision
from utils import detect_prompt_injection


def load_data():
    claims_df = pd.read_csv("../dataset/claims.csv")
    history_df = pd.read_csv("../dataset/user_history.csv")
    evidence_df = pd.read_csv("../dataset/evidence_requirements.csv")

    return claims_df, history_df, evidence_df


def process_claim(row, history_df, evidence_df):

    parsed_claim = parse_claim(
        user_claim=row["user_claim"],
        claim_object=row["claim_object"]
    )

    image_analysis = analyze_images(
        image_paths=row["image_paths"]
    )

    risk_analysis = analyze_user_history(
        user_id=row["user_id"],
        history_df=history_df
    )

    evidence_check = validate_evidence(
        parsed_claim=parsed_claim,
        image_analysis=image_analysis,
        evidence_df=evidence_df
    )

    injection_detected = detect_prompt_injection(
        row["user_claim"]
    )

    if injection_detected:
        risk_analysis["risk_flags"].append(
            "text_instruction_present"
        )

        risk_analysis["risk_flags"].append(
            "manual_review_required"
        )

    result = make_decision(
        row=row,
        parsed_claim=parsed_claim,
        image_analysis=image_analysis,
        risk_analysis=risk_analysis,
        evidence_check=evidence_check
    )

    return result


def main():

    claims_df, history_df, evidence_df = load_data()

    results = []

    for _, row in tqdm(claims_df.iterrows(), total=len(claims_df)):

        result = process_claim(
            row=row,
            history_df=history_df,
            evidence_df=evidence_df
        )

        results.append(result)

    output_df = pd.DataFrame(results)

    output_df.to_csv("../output.csv", index=False)

    print("Output generated successfully")


if __name__ == "__main__":
    main()