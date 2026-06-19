def analyze_user_history(user_id, history_df):

    user_row = history_df[
        history_df["user_id"] == user_id
    ]

    if user_row.empty:
        return {
            "history_risk": False,
            "risk_flags": []
        }

    user_row = user_row.iloc[0]

    risk_flags = []

    if user_row["rejected_claim"] >= 3:
        risk_flags.append("user_history_risk")

    if user_row["manual_review_claim"] >= 2:
        risk_flags.append("manual_review_required")

    if user_row["last_90_days_claim_count"] >= 5:
        risk_flags.append("user_history_risk")

    return {
        "history_risk": len(risk_flags) > 0,
        "risk_flags": list(set(risk_flags))
    }