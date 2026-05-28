import numpy as np
import pandas as pd


def _clip01(x: float) -> float:
    return max(0.0, min(1.0, float(x)))


def generate_baseline_dataset(n_examples: int = 150, seed: int = 42, base_quality: float = 0.68) -> pd.DataFrame:
    rng = np.random.default_rng(seed)
    rows = []

    task_types = ["classification", "qa", "instruction_following"]
    prompts = {
        "classification": "Classify this customer ticket as billing, technical, or account-related.",
        "qa": "Answer this question using the provided policy.",
        "instruction_following": "Rewrite the message in a professional tone.",
    }
    task_risk = {
        "classification": 0.50,
        "qa": 0.68,
        "instruction_following": 0.42,
    }

    for i in range(1, n_examples + 1):
        ex_id = f"ex_{i:03d}"
        task_type = str(rng.choice(task_types))
        input_text = prompts[task_type]

        difficulty = _clip01(rng.beta(2.2, 2.0))
        risk = _clip01(task_risk[task_type] + rng.normal(0, 0.08))

        human_score = _clip01(base_quality - 0.20 * difficulty + rng.normal(0, 0.045))
        judge_conf = _clip01(1.0 - difficulty + rng.normal(0, 0.08))
        disagreement = _clip01(0.60 * difficulty + 0.30 * (1.0 - judge_conf) + rng.normal(0, 0.05))

        noise_scale = 0.03 + 0.10 * difficulty + 0.07 * (1.0 - judge_conf) + 0.06 * disagreement
        auto_score = _clip01(human_score + rng.normal(0, noise_scale))

        model_output = "Baseline model response with moderate quality and occasional uncertainty."

        rows.append(
            {
                "example_id": ex_id,
                "task_type": task_type,
                "input_text": input_text,
                "model_name": "baseline_model",
                "model_output": model_output,
                "auto_score": auto_score,
                "judge_confidence": judge_conf,
                "judge_disagreement": disagreement,
                "difficulty_score": difficulty,
                "risk_score": risk,
                "human_score": human_score,
            }
        )

    return pd.DataFrame(rows)
