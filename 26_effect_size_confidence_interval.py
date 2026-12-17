
# ============================================================
# CELL 26
# FILE NAME: 26_effect_size_confidence_interval.py
# PURPOSE: Estimate effect size and confidence intervals
# PAPER SECTION: Statistical Evaluation and Discussion
# ============================================================

import numpy as np
import pandas as pd

# ------------------------------------------------------------
# BOOTSTRAP CONFIGURATION
# ------------------------------------------------------------

BOOTSTRAP_ITERATIONS = 10000
CONFIDENCE_LEVEL = 0.95

rng = np.random.default_rng(42)

# ------------------------------------------------------------
# BOOTSTRAP WORKLOAD-WISE IMPROVEMENT
# ------------------------------------------------------------

effect_records = []

for _, static_row in baseline_raw_df.iterrows():

    n_qubits = static_row["Qubits"]

    adaptive_row = adaptive_raw_df[
        adaptive_raw_df["Qubits"] == n_qubits
    ].iloc[0]

    static_times = np.asarray(
        static_row["Execution_Times"], dtype=float
    )

    adaptive_times = np.asarray(
        adaptive_row["Execution_Times"], dtype=float
    )

    observed_static = np.median(static_times)
    observed_adaptive = np.median(adaptive_times)

    observed_improvement = (
        (observed_static - observed_adaptive)
        / observed_static
    ) * 100

    bootstrap_improvements = []

    for _ in range(BOOTSTRAP_ITERATIONS):

        static_sample = rng.choice(
            static_times,
            size=len(static_times),
            replace=True
        )

        adaptive_sample = rng.choice(
            adaptive_times,
            size=len(adaptive_times),
            replace=True
        )

        static_median = np.median(static_sample)
        adaptive_median = np.median(adaptive_sample)

        improvement = (
            (static_median - adaptive_median)
            / static_median
        ) * 100

        bootstrap_improvements.append(improvement)

    lower_bound = np.percentile(
        bootstrap_improvements, 2.5
    )

    upper_bound = np.percentile(
        bootstrap_improvements, 97.5
    )

    effect_records.append({
        "Qubits": n_qubits,
        "Static_Median_sec": observed_static,
        "Adaptive_Median_sec": observed_adaptive,
        "Improvement_Percentage": observed_improvement,
        "CI_Lower_95": lower_bound,
        "CI_Upper_95": upper_bound
    })

# ------------------------------------------------------------
# DISPLAY RESULTS
# ------------------------------------------------------------

effect_size_df = pd.DataFrame(effect_records)

print("=" * 90)
print("EFFECT SIZE AND 95% BOOTSTRAP CONFIDENCE INTERVALS")
print("=" * 90)

print(effect_size_df.round(5).to_string(index=False))

# ------------------------------------------------------------
# EXPORT RESULTS
# ------------------------------------------------------------

effect_size_df.to_csv(
    "effect_size_confidence_intervals.csv",
    index=False
)

print("\nEffect size analysis exported successfully.")
print("Bootstrap iterations:", BOOTSTRAP_ITERATIONS)
print("Confidence level:", CONFIDENCE_LEVEL * 100, "%")
