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


def main() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)

    df = generate_baseline_dataset(
        n_examples=N_EXAMPLES,
        seed=RANDOM_SEED,
        base_quality=MODEL_BASE_QUALITY,
    )
    df.to_csv(DATA_PATH, index=False)

    sim = run_baseline_budget_grid(df, REVIEW_BUDGETS, n_runs=100, seed=RANDOM_SEED)
    sim.to_csv(RESULTS_PATH, index=False)

    plot_baseline_agreement(sim, PLOT_PATH)

    print(f"Generated dataset rows: {len(df)}")
    print("\nBaseline budget simulation summary:")
    print(sim.to_string(index=False))
    print("\nSaved outputs to data/ and results/")


if __name__ == "__main__":
    main()
