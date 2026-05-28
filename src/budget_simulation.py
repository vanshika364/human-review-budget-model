import numpy as np
import pandas as pd


def simulate_baseline_budget(df: pd.DataFrame, budget: float, n_runs: int = 100, seed: int = 42) -> dict:
    rng = np.random.default_rng(seed)
    n = len(df)
    review_n = max(1, int(round(n * budget)))

    # Proxy metric for one-model baseline:
    # agreement with full-human quality bucket (>=0.5 good)
    full_human_good = (df["human_score"] >= 0.5).astype(int)

    agreements = []
    blended_means = []

    for _ in range(n_runs):
        idx = rng.choice(df.index.to_numpy(), size=review_n, replace=False)
        blended = df["auto_score"].copy()
        blended.loc[idx] = df.loc[idx, "human_score"]

        blended_good = (blended >= 0.5).astype(int)
        agreement = (blended_good == full_human_good).mean()

        agreements.append(float(agreement))
        blended_means.append(float(blended.mean()))

    return {
        "strategy": "random_review_baseline_only",
        "budget": float(budget),
        "mean_top1_proxy_agreement": float(np.mean(agreements)),
        "mean_blended_score": float(np.mean(blended_means)),
        "reviewed_rows": int(review_n),
        "total_rows": int(n),
        "estimated_cost_savings": float(1.0 - budget),
    }


def run_baseline_budget_grid(df: pd.DataFrame, budgets: list[float], n_runs: int = 100, seed: int = 42) -> pd.DataFrame:
    rows = [simulate_baseline_budget(df, b, n_runs=n_runs, seed=seed) for b in budgets]
    return pd.DataFrame(rows)
