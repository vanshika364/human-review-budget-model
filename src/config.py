from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_ROOT / "data"
RESULTS_DIR = PROJECT_ROOT / "results"

DATA_PATH = DATA_DIR / "simulated_llm_eval_outputs.csv"
RESULTS_PATH = RESULTS_DIR / "baseline_budget_results.csv"
PLOT_PATH = RESULTS_DIR / "baseline_top1_proxy_by_budget.png"

RANDOM_SEED = 42
N_EXAMPLES = 150
MODEL_NAME = "baseline_model"
MODEL_BASE_QUALITY = 0.68
REVIEW_BUDGETS = [0.05, 0.10, 0.20, 0.30, 0.50]
