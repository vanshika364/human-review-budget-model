from src.budget_predictor import (
    compute_early_evaluation_signals,
    heuristic_budget_recommendation,
)
from src.config import (
    DATA_DIR,
    DATA_PATH,
    MODEL_BASE_QUALITY,
    N_EXAMPLES,
    PLOT_PATH,
    RANDOM_SEED,
    RESULTS_DIR,
    RESULTS_PATH,
    REVIEW_BUDGETS,
)
from src.generate_data import generate_baseline_dataset
from src.budget_simulation import run_baseline_budget_grid
from src.plotting import plot_baseline_agreement
from src.utils import ensure_dirs


def main() -> None:
    ensure_dirs(DATA_DIR, RESULTS_DIR)

    df = generate_baseline_dataset(
        n_examples=N_EXAMPLES,
        seed=RANDOM_SEED,
        base_quality=MODEL_BASE_QUALITY,
    )
    df.to_csv(DATA_PATH, index=False)

    sim = run_baseline_budget_grid(df, REVIEW_BUDGETS, n_runs=100, seed=RANDOM_SEED)
    sim.to_csv(RESULTS_PATH, index=False)

    plot_baseline_agreement(sim, PLOT_PATH)

    signals = compute_early_evaluation_signals(df)
    recommended_budget = heuristic_budget_recommendation(signals)

    print(f"Generated dataset rows: {len(df)}")
    print("\nBaseline budget simulation summary:")
    print(sim.to_string(index=False))

    print("\nEarly evaluation signals:")
    for k, v in signals.items():
        print(f"{k}: {v:.3f}")

    print(f"\nRecommended initial human review budget: {recommended_budget:.2f}")
    print("\nSaved outputs to data/ and results/")


if __name__ == "__main__":
    main()
