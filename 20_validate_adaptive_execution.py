
# ============================================================
# CELL 20
# FILE NAME: 20_validate_adaptive_execution.py
# PURPOSE: Validate adaptive execution measurements
# PAPER SECTION: Performance Evaluation
# ============================================================

import pandas as pd

# ------------------------------------------------------------
# REFERENCE ADAPTIVE MEDIAN TIMES FROM THE PAPER (SECONDS)
# ------------------------------------------------------------

paper_adaptive = pd.DataFrame({
    "Qubits": [3, 5, 7, 9, 11],
    "Paper_Adaptive_Median": [
        0.002599,
        0.004439,
        0.003017,
        0.007317,
        0.007667
    ]
})

# ------------------------------------------------------------
# MERGE WITH OUR ADAPTIVE RESULTS
# ------------------------------------------------------------

adaptive_validation_df = adaptive_results_df.merge(
    paper_adaptive,
    on="Qubits",
    how="left"
)

# ------------------------------------------------------------
# CALCULATE DEVIATION FROM PAPER
# ------------------------------------------------------------

adaptive_validation_df["Time_Difference"] = (
    adaptive_validation_df["Median_Time_sec"]
    - adaptive_validation_df["Paper_Adaptive_Median"]
)

adaptive_validation_df["Difference_Percentage"] = (
    adaptive_validation_df["Time_Difference"]
    / adaptive_validation_df["Paper_Adaptive_Median"]
) * 100

# ------------------------------------------------------------
# DISPLAY VALIDATION RESULTS
# ------------------------------------------------------------

print("=" * 75)
print("ADAPTIVE EXECUTION TIME VALIDATION")
print("=" * 75)

print(
    adaptive_validation_df[
        [
            "Qubits",
            "Median_Time_sec",
            "Paper_Adaptive_Median",
            "Time_Difference",
            "Difference_Percentage"
        ]
    ].to_string(index=False)
)

# ------------------------------------------------------------
# EXPORT VALIDATION RESULTS
# ------------------------------------------------------------

adaptive_validation_df.to_csv(
    "adaptive_execution_validation.csv",
    index=False
)

print("\nAdaptive validation report exported successfully.")
