# How Much Human Review Is Enough? (Baseline Only)

Predicting Human Review Budgets for Reliable LLM Evaluation Decisions

## Overview
This repository is a baseline-only research prototype that estimates how much human review is needed when evaluating a single LLM system.

It simulates model outputs, combines human and automated scoring at different review budgets, and reports how reliably partial review tracks full human review decisions.

## Scope
- One candidate system: `baseline_model`
- Synthetic evaluation dataset with 150 examples
- Budget simulation at 5%, 10%, 20%, 30%, and 50% review
- Early-signal heuristic for recommending an initial review budget

## Why This Prototype
Evaluation teams often face two constraints:
- Full human review is expensive
- Fully automated review can be noisy

This baseline framework gives a practical starting point for planning review coverage before scaling to multi-model ranking.

## Method
1. Generate synthetic examples with:
   - `auto_score`
   - `judge_confidence`
   - `judge_disagreement`
   - `difficulty_score`
   - `risk_score`
   - `human_score`
2. Simulate selective human review at each budget.
3. Blend scores:
   - reviewed rows use `human_score`
   - unreviewed rows use `auto_score`
4. Compare blended decisions to full-human decisions using an agreement proxy.
5. Compute early signals and recommend a starting review budget.

## Run
```bash
pip install -r requirements.txt
python run_pipeline.py
```

## Outputs
- `data/simulated_llm_eval_outputs.csv`
- `results/baseline_budget_results.csv`
- `results/baseline_top1_proxy_by_budget.png`

## Notes
- This is a research prototype, not a production evaluation service.
- Data is simulated and intended for experimentation.
- Current implementation is intentionally baseline-only by design.
