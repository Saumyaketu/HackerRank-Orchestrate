import sys
import os

sys.path.append(
    os.path.abspath("..")
)

import pandas as pd
from tqdm import tqdm

from claim_parser import parse_claim
from image_analyzer import analyze_images
from risk_analyzer import analyze_user_history
from evidence_validator import validate_evidence
from decision_engine import make_decision
from utils import detect_prompt_injection


def load_sample_data():

    sample_df = pd.read_csv(
        "../../dataset/sample_claims.csv"
    )

    history_df = pd.read_csv(
        "../../dataset/user_history.csv"
    )

    evidence_df = pd.read_csv(
        "../../dataset/evidence_requirements.csv"
    )

    return sample_df, history_df, evidence_df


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


def evaluate():

    sample_df, history_df, evidence_df = (
        load_sample_data()
    )

    predictions = []

    for _, row in tqdm(
        sample_df.iterrows(),
        total=len(sample_df)
    ):

        result = process_claim(
            row=row,
            history_df=history_df,
            evidence_df=evidence_df
        )

        predictions.append(result)

    pred_df = pd.DataFrame(
        predictions
    )

    # -------- compare metrics --------

    total = len(sample_df)

    metrics = [
        "issue_type",
        "object_part",
        "claim_status",
        "valid_image",
        "severity"
    ]

    print("\nEvaluation Results")
    print("-" * 40)

    for metric in metrics:

        correct = (
            pred_df[metric]
            ==
            sample_df[metric]
        ).sum()

        accuracy = correct / total

        print(
            f"{metric}: "
            f"{correct}/{total} "
            f"({accuracy:.2%})"
        )

    # overall exact match

    exact_match = 0

    for i in range(total):

        if (
            pred_df.loc[i, "issue_type"]
            ==
            sample_df.loc[i, "issue_type"]
            and
            pred_df.loc[i, "claim_status"]
            ==
            sample_df.loc[i, "claim_status"]
        ):

            exact_match += 1

    print("-" * 40)

    print(
        "Overall exact match:",
        f"{exact_match}/{total}",
        f"({exact_match/total:.2%})"
    )

    # save predictions for inspection

    pred_df.to_csv(
        "sample_predictions.csv",
        index=False
    )

    print(
        "\nSaved sample_predictions.csv"
    )


if __name__ == "__main__":
    evaluate()