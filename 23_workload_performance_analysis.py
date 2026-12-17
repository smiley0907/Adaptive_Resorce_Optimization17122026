
# ============================================================
# CELL 23
# FILE NAME: 23_workload_performance_analysis.py
# PURPOSE: Analyze performance improvement for each workload
# PAPER SECTION: Performance Evaluation and Discussion
# ============================================================

import pandas as pd

# ------------------------------------------------------------
# CALCULATE WORKLOAD-WISE PERFORMANCE
# ------------------------------------------------------------

workload_analysis_df = performance_comparison_df.copy()

workload_analysis_df["Improvement_Percentage"] = (
    (
        workload_analysis_df["Static_Median_Time_sec"]
        - workload_analysis_df["Adaptive_Median_Time_sec"]
    )
    / workload_analysis_df["Static_Median_Time_sec"]
) * 100

# ------------------------------------------------------------
# CLASSIFY PERFORMANCE
# ------------------------------------------------------------

def classify_performance(value):
    if value > 0:
        return "Improvement"
    elif value < 0:
        return "Regression"
    else:
        return "No Change"

workload_analysis_df["Performance_Status"] = (
    workload_analysis_df["Improvement_Percentage"]
    .apply(classify_performance)
)

# ------------------------------------------------------------
# DISPLAY RESULTS
# ------------------------------------------------------------

print("=" * 85)
print("WORKLOAD-WISE PERFORMANCE ANALYSIS")
print("=" * 85)

print(
    workload_analysis_df[
        [
            "Qubits",
            "Static_Median_Time_sec",
            "Adaptive_Median_Time_sec",
            "Improvement_Percentage",
            "Performance_Status"
        ]
    ].round(6).to_string(index=False)
)

# ------------------------------------------------------------
# SUMMARY
# ------------------------------------------------------------

print("\nPERFORMANCE SUMMARY")
print("-" * 55)

print(
    "Improved workloads:",
    (workload_analysis_df["Performance_Status"] == "Improvement").sum()
)

print(
    "Regressed workloads:",
    (workload_analysis_df["Performance_Status"] == "Regression").sum()
)

print(
    "Unchanged workloads:",
    (workload_analysis_df["Performance_Status"] == "No Change").sum()
)

# ------------------------------------------------------------
# EXPORT
# ------------------------------------------------------------

workload_analysis_df.to_csv(
    "workload_performance_analysis.csv",
    index=False
)

print("\nWorkload analysis exported successfully.")
