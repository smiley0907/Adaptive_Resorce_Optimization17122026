
# ============================================================
# CELL 27
# FILE NAME: 27_confidence_interval_visualization.py
# PURPOSE: Visualize workload-wise improvements and confidence intervals
# PAPER SECTION: Performance Evaluation
# ============================================================

import matplotlib.pyplot as plt
import numpy as np

# ------------------------------------------------------------
# PREPARE DATA
# ------------------------------------------------------------

qubits = effect_size_df["Qubits"].astype(str)

improvements = effect_size_df[
    "Improvement_Percentage"
].to_numpy()

lower = effect_size_df[
    "CI_Lower_95"
].to_numpy()

upper = effect_size_df[
    "CI_Upper_95"
].to_numpy()

# Asymmetric confidence interval errors
lower_error = improvements - lower
upper_error = upper - improvements

# ------------------------------------------------------------
# CREATE FIGURE
# ------------------------------------------------------------

plt.figure(figsize=(10, 6))

plt.errorbar(
    qubits,
    improvements,
    yerr=[lower_error, upper_error],
    fmt="o",
    capsize=6,
    markersize=8
)

plt.axhline(
    y=0,
    linestyle="--",
    linewidth=1
)

plt.title(
    "Workload-wise Performance Improvement with 95% CI"
)

plt.xlabel("Number of Qubits")
plt.ylabel("Execution Time Improvement (%)")

plt.grid(
    True,
    linestyle="--",
    alpha=0.5
)

plt.tight_layout()

# ------------------------------------------------------------
# SAVE PUBLICATION FIGURE
# ------------------------------------------------------------

plt.savefig(
    "workload_improvement_confidence_intervals.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Confidence interval visualization saved.")
