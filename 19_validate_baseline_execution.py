
# ============================================================
# CELL 19
# FILE NAME: 19_validate_baseline_execution.py
# PURPOSE: Compare baseline execution times with paper values
# PAPER SECTION: Experimental Results
# ============================================================

import pandas as pd

# ------------------------------------------------------------
# REFERENCE BASELINE VALUES FROM THE PAPER (SECONDS)
# ------------------------------------------------------------

paper_baseline = pd.DataFrame({
    "Qubits": [3, 5, 7, 9, 11],
    "Paper_Median_Time": [
        0.004005,
        0.004423,
        0.004540,
        0.006291,
        0.007925
    ]
})

# ------------------------------------------------------------
# MERGE WITH OUR MEASURED BASELINE RESULTS
# ------------------------------------------------------------

baseline_validation_df = baseline_results_df.merge(
    paper_baseline,
    on="Qubits",
    how="left"
)

# ------------------------------------------------------------
# CALCULATE DIFFERENCE
# ------------------------------------------------------------

baseline_validation_df["Time_Difference"] = (
    baseline_validation_df["Median_Time_sec"]
    - baseline_validation_df["Paper_Median_Time"]
)

baseline_validation_df["Difference_Percentage"] = (
    baseline_validation_df["Time_Difference"]
    / baseline_validation_df["Paper_Median_Time"]
) * 100

# ------------------------------------------------------------
# DISPLAY RESULTS
# ------------------------------------------------------------

print("=" * 75)
print("BASELINE EXECUTION TIME VALIDATION")
print("=" * 75)

print(
    baseline_validation_df[
        [
            "Qubits",
            "Median_Time_sec",
            "Paper_Median_Time",
            "Time_Difference",
            "Difference_Percentage"
        ]
    ].to_string(index=False)
)

# ------------------------------------------------------------
# EXPORT VALIDATION
# ------------------------------------------------------------

baseline_validation_df.to_csv(
    "baseline_execution_validation.csv",
    index=False
)

print("\nBaseline validation report exported.")

print(
    "\nNote: Timing differences are diagnostic, not proof of"
    " an implementation error."
)
