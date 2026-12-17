
# ============================================================
# CELL 22
# FILE NAME: 22_final_experiment_summary.py
# PURPOSE: Final experimental completion and reproducibility check
# PAPER SECTION: Results and Conclusion
# ============================================================

import os
import pandas as pd

# ------------------------------------------------------------
# CHECK REQUIRED DATASETS
# ------------------------------------------------------------

required_files = [
    "circuit_characterization.csv",
    "baseline_results.csv",
    "adaptive_resource_score.csv",
    "candidate_resource_evaluation.csv",
    "selected_adaptive_resources.csv",
    "adaptive_execution_raw.pkl",
    "adaptive_results.csv",
    "static_vs_adaptive_comparison.csv",
    "performance_improvement_results.csv",
    "circuit_characteristics_validation.csv",
    "baseline_execution_validation.csv",
    "adaptive_execution_validation.csv",
    "consolidated_research_validation.csv",
    "Adaptive_Quantum_Resource_Optimization_Results.xlsx"
]

print("=" * 75)
print("FINAL EXPERIMENTAL COMPLETION CHECK")
print("=" * 75)

for file in required_files:
    status = "AVAILABLE" if os.path.exists(file) else "MISSING"
    print(f"{file}: {status}")

# ------------------------------------------------------------
# SUMMARIZE MEASURED PERFORMANCE
# ------------------------------------------------------------

print("\nPERFORMANCE SUMMARY")
print("-" * 55)

print(
    "Number of workloads:",
    len(improvement_df)
)

print(
    "Average static median time:",
    round(
        performance_comparison_df[
            "Static_Median_Time_sec"
        ].mean(),
        6),
    "seconds"
)

print(
    "Average adaptive median time:",
    round(
        performance_comparison_df[
            "Adaptive_Median_Time_sec"
        ].mean(),
        6),
    "seconds"
)

print(
    "Overall measured improvement:",
    round(
        (
            performance_comparison_df[
                "Static_Median_Time_sec"
            ].mean()
            -
            performance_comparison_df[
                "Adaptive_Median_Time_sec"
            ].mean()
        )
        /
        performance_comparison_df[
            "Static_Median_Time_sec"
        ].mean()
        * 100,
        2
    ),
    "%"
)

# ------------------------------------------------------------
# FINAL STATUS
# ------------------------------------------------------------

missing_files = [
    file for file in required_files
    if not os.path.exists(file)
]

print("\nFINAL STATUS")
print("-" * 55)

if not missing_files:
    print("All expected output files are available.")
else:
    print("Some output files are missing:")
    for file in missing_files:
        print("-", file)

print("\nExperimental workflow execution check completed.")
print("Scientific validation and interpretation are still required.")
