import pandas as pd


def compute_early_evaluation_signals(df: pd.DataFrame) -> dict:
    """Compute simple early signals for baseline-only evaluation."""
    return {
        "mean_auto_score": float(df["auto_score"].mean()),
        "mean_judge_confidence": float(df["judge_confidence"].mean()),
        "mean_judge_disagreement": float(df["judge_disagreement"].mean()),
        "mean_difficulty": float(df["difficulty_score"].mean()),
        "mean_risk": float(df["risk_score"].mean()),
        "auto_score_variance": float(df["auto_score"].var(ddof=0)),
    }


def heuristic_budget_recommendation(signals: dict) -> float:
    """
    Baseline-only heuristic budget recommendation.

    Start at 0.20 and increase/decrease based on uncertainty and difficulty.
    Returns one of: 0.10, 0.20, 0.30, 0.50
    """
    budget = 0.20
    pressure = 0

    if signals["mean_judge_disagreement"] > 0.45:
        pressure += 1
    if signals["mean_judge_confidence"] < 0.60:
        pressure += 1
    if signals["mean_difficulty"] > 0.55:
        pressure += 1
    if signals["mean_risk"] > 0.60:
        pressure += 1
    if signals["auto_score_variance"] > 0.035:
        pressure += 1

    if pressure >= 4:
        budget = 0.50
    elif pressure >= 2:
        budget = 0.30
    elif pressure == 0 and signals["mean_judge_disagreement"] < 0.30:
        budget = 0.10

    return budget
