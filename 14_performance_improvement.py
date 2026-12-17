
# ============================================================
# CELL 14
# FILE NAME: 14_performance_improvement.py
# PURPOSE: Calculate execution-time improvement percentages
# PAPER SECTION: Performance Improvement
# ============================================================

import numpy as np
import pandas as pd

# ------------------------------------------------------------
# COPY PERFORMANCE COMPARISON DATA
# ------------------------------------------------------------

improvement_df = performance_comparison_df.copy()

# ------------------------------------------------------------
# CALCULATE EXECUTION-TIME IMPROVEMENT
# ------------------------------------------------------------

improvement_df["Improvement_Percent"] = (

    (
        improvement_df["Static_Median_Time_sec"]
        - improvement_df["Adaptive_Median_Time_sec"]
    )

    / improvement_df["Static_Median_Time_sec"]

) * 100

# ------------------------------------------------------------
# IDENTIFY PERFORMANCE OUTCOME
# ------------------------------------------------------------

def classify_performance(value):

    if value > 0:
        return "Improvement"

    elif value < 0:
        return "Performance Regression"

    else:
        return "No Change"


improvement_df["Performance_Status"] = (
    improvement_df["Improvement_Percent"].apply(
        classify_performance
    )
)

# ------------------------------------------------------------
# CALCULATE OVERALL MEDIAN-BASED IMPROVEMENT
# ------------------------------------------------------------

overall_static_median = (
    improvement_df["Static_Median_Time_sec"].mean()
)

overall_adaptive_median = (
    improvement_df["Adaptive_Median_Time_sec"].mean()
)

overall_improvement = (

    (
        overall_static_median
        - overall_adaptive_median
    )

    / overall_static_median

) * 100

# ------------------------------------------------------------
# DISPLAY WORKLOAD-WISE RESULTS
# ------------------------------------------------------------

print("=" * 100)
print("WORKLOAD-WISE PERFORMANCE IMPROVEMENT")
print("=" * 100)

display(
    improvement_df[
        [
            "Qubits",
            "Static_Median_Time_sec",
            "Adaptive_Median_Time_sec",
            "Improvement_Percent",
            "Performance_Status"
        ]
    ].round(6)
)

# ------------------------------------------------------------
# DISPLAY OVERALL RESULTS
# ------------------------------------------------------------

print("\nOVERALL PERFORMANCE SUMMARY")

print(
    f"Average of static workload medians: "
    f"{overall_static_median:.6f} seconds"
)

print(
    f"Average of adaptive workload medians: "
    f"{overall_adaptive_median:.6f} seconds"
)

print(
    f"Overall execution-time improvement: "
    f"{overall_improvement:.2f}%"
)

# ------------------------------------------------------------
# EXPORT RESULTS
# ------------------------------------------------------------

improvement_df.to_csv(
    "performance_improvement_results.csv",
    index=False
)

print("\nPerformance improvement calculation completed.")
print("File: performance_improvement_results.csv")
