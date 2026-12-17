
# ============================================================
# CELL 24
# FILE NAME: 24_execution_stability_analysis.py
# PURPOSE: Evaluate execution-time measurement stability
# PAPER SECTION: Performance Evaluation and Discussion
# ============================================================

import pandas as pd

# ------------------------------------------------------------
# IDENTIFY STANDARD DEVIATION COLUMNS
# ------------------------------------------------------------

def find_column(df, keyword):
    matches = [
        col for col in df.columns
        if keyword.lower() in col.lower()
    ]

    if not matches:
        raise ValueError(
            f"No column containing '{keyword}' found. "
            f"Available columns: {list(df.columns)}"
        )

    return matches[0]


baseline_std_col = find_column(
    baseline_results_df, "std"
)

adaptive_std_col = find_column(
    adaptive_results_df, "std"
)

baseline_mean_col = find_column(
    baseline_results_df, "mean"
)

adaptive_mean_col = find_column(
    adaptive_results_df, "mean"
)

# ------------------------------------------------------------
# PREPARE STABILITY DATA
# ------------------------------------------------------------

stability_df = pd.DataFrame({
    "Qubits": baseline_results_df["Qubits"],
    "Static_Mean": baseline_results_df[baseline_mean_col],
    "Static_Std": baseline_results_df[baseline_std_col],
    "Adaptive_Mean": adaptive_results_df[adaptive_mean_col],
    "Adaptive_Std": adaptive_results_df[adaptive_std_col]
})

# ------------------------------------------------------------
# CALCULATE COEFFICIENT OF VARIATION
# ------------------------------------------------------------

stability_df["Static_CV_Percentage"] = (
    stability_df["Static_Std"]
    / stability_df["Static_Mean"]
) * 100

stability_df["Adaptive_CV_Percentage"] = (
    stability_df["Adaptive_Std"]
    / stability_df["Adaptive_Mean"]
) * 100

# ------------------------------------------------------------
# COMPARE VARIABILITY
# ------------------------------------------------------------

stability_df["CV_Difference_Percentage"] = (
    stability_df["Adaptive_CV_Percentage"]
    - stability_df["Static_CV_Percentage"]
)

stability_df["Stability_Observation"] = stability_df[
    "CV_Difference_Percentage"
].apply(
    lambda value:
        "Lower adaptive variability"
        if value < 0
        else (
            "Higher adaptive variability"
            if value > 0
            else "Equal variability"
        )
)

# ------------------------------------------------------------
# DISPLAY RESULTS
# ------------------------------------------------------------

print("=" * 85)
print("EXECUTION TIME STABILITY ANALYSIS")
print("=" * 85)

print(
    stability_df.round(4).to_string(index=False)
)

# ------------------------------------------------------------
# EXPORT RESULTS
# ------------------------------------------------------------

stability_df.to_csv(
    "execution_stability_analysis.csv",
    index=False
)

print("\nStability analysis exported successfully.")
