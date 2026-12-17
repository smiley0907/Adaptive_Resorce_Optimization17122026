
# ============================================================
# CELL 25
# FILE NAME: 25_statistical_significance_analysis.py
# PURPOSE: Statistical testing of execution-time differences
# PAPER SECTION: Statistical Evaluation
# ============================================================

import numpy as np
import pandas as pd
from scipy.stats import ttest_ind, mannwhitneyu

# ------------------------------------------------------------
# COLLECT RAW EXECUTION MEASUREMENTS
# ------------------------------------------------------------

statistical_records = []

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

    # Welch's independent-samples t-test
    welch_result = ttest_ind(
        static_times,
        adaptive_times,
        equal_var=False
    )

    # Mann-Whitney U test
    mannwhitney_result = mannwhitneyu(
        static_times,
        adaptive_times,
        alternative="two-sided"
    )

    statistical_records.append({
        "Qubits": n_qubits,
        "Static_Sample_Count": len(static_times),
        "Adaptive_Sample_Count": len(adaptive_times),
        "Welch_T_Statistic": welch_result.statistic,
        "Welch_P_Value": welch_result.pvalue,
        "Mann_Whitney_U": mannwhitney_result.statistic,
        "Mann_Whitney_P_Value": mannwhitney_result.pvalue
    })

# ------------------------------------------------------------
# APPLY HOLM MULTIPLE-TEST CORRECTION
# ------------------------------------------------------------

stats_df = pd.DataFrame(statistical_records)

def holm_adjust(p_values):

    p_values = np.asarray(p_values, dtype=float)
    count = len(p_values)

    order = np.argsort(p_values)
    adjusted = np.empty(count)

    running_max = 0.0

    for rank, index in enumerate(order):
        corrected = (count - rank) * p_values[index]
        running_max = max(running_max, corrected)
        adjusted[index] = min(running_max, 1.0)

    return adjusted

stats_df["Holm_Adjusted_P_Value"] = holm_adjust(
    stats_df["Mann_Whitney_P_Value"]
)

# ------------------------------------------------------------
# INTERPRET RESULTS AT 5% SIGNIFICANCE LEVEL
# ------------------------------------------------------------

stats_df["Statistical_Conclusion"] = np.where(
    stats_df["Holm_Adjusted_P_Value"] < 0.05,
    "Statistically significant difference",
    "No statistically significant difference"
)

# ------------------------------------------------------------
# DISPLAY RESULTS
# ------------------------------------------------------------

print("=" * 85)
print("STATISTICAL SIGNIFICANCE ANALYSIS")
print("=" * 85)

print(stats_df.round(6).to_string(index=False))

print("\nSignificance threshold: 0.05")
print("Test used for corrected conclusions: Mann-Whitney U")
print("Multiple-testing correction: Holm")

# ------------------------------------------------------------
# EXPORT RESULTS
# ------------------------------------------------------------

stats_df.to_csv(
    "statistical_significance_analysis.csv",
    index=False
)

print("\nStatistical analysis exported successfully.")
