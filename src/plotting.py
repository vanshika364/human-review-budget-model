from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def plot_baseline_agreement(results: pd.DataFrame, output_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(8, 5))
    r = results.sort_values("budget")
    ax.plot(r["budget"], r["mean_top1_proxy_agreement"], marker="o", linewidth=2)
    ax.set_title("Baseline Agreement Proxy by Review Budget")
    ax.set_xlabel("Review Budget")
    ax.set_ylabel("Mean Agreement")
    ax.set_ylim(0, 1.05)
    ax.grid(alpha=0.3, linestyle="--")
    fig.tight_layout()
    fig.savefig(output_path, dpi=180)
    plt.close(fig)
