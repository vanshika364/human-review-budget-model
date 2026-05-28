# How Much Human Review Is Enough? (Baseline Only)

Minimal research prototype for estimating human review budget in LLM evaluation.

## What This Does
- Simulates evaluation data for one system: `baseline_model`
- Mixes `human_score` and `auto_score` at different review budgets
- Reports agreement vs full-human decisions
- Recommends an initial review budget from early signals

## Run
```bash
pip install -r requirements.txt
python run_pipeline.py
```

## Results (Simulated)
From the current run (`n=150` examples):

| Review Budget | Agreement |
| --- | --- |
| 0.05 | 0.747 |
| 0.10 | 0.760 |
| 0.20 | 0.785 |
| 0.30 | 0.807 |
| 0.50 | 0.867 |

Recommended initial review budget: **0.30**

## Outputs
- `data/simulated_llm_eval_outputs.csv`
- `results/baseline_budget_results.csv`
- `results/baseline_top1_proxy_by_budget.png`
- `results/summary.txt`

## Note
These are simulated results for methodology demonstration only, not real benchmark outcomes.
