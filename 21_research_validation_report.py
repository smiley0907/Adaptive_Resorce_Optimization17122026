
# ============================================================
# CELL 21
# FILE NAME: 21_research_validation_report.py
# PURPOSE: Consolidate experimental validation results
# PAPER SECTION: Experimental Results and Discussion
# ============================================================

import pandas as pd

# ------------------------------------------------------------
# MERGE ALL VALIDATION DATASETS
# ------------------------------------------------------------

research_validation_df = (
    validation_df[
        [
            "Qubits",
            "Gate_Count",
            "Paper_Gate_Count",
            "Circuit_Depth",
            "Paper_Circuit_Depth",
            "Overall_Match"
        ]
    ]
    .merge(
        baseline_validation_df[
            [
                "Qubits",
                "Median_Time_sec",
                "Paper_Median_Time",
                "Difference_Percentage"
            ]
        ],
        on="Qubits"
    )
    .merge(
        adaptive_validation_df[
            [
                "Qubits",
                "Median_Time_sec",
                "Paper_Adaptive_Median",
                "Difference_Percentage"
            ]
        ],
        on="Qubits",
        suffixes=("_Baseline", "_Adaptive")
    )
)

# ------------------------------------------------------------
# DISPLAY CONSOLIDATED REPORT
# ------------------------------------------------------------

print("=" * 85)
print("CONSOLIDATED RESEARCH VALIDATION REPORT")
print("=" * 85)

print(research_validation_df.to_string(index=False))

# ------------------------------------------------------------
# VALIDATION SUMMARY
# ------------------------------------------------------------

print("\nVALIDATION SUMMARY")
print("-" * 55)

print(
    "Circuit workloads matching paper:",
    research_validation_df["Overall_Match"].sum(),
    "out of",
    len(research_validation_df)
)

print(
    "Average absolute baseline timing deviation:",
    round(
        research_validation_df[
            "Difference_Percentage_Baseline"
        ].abs().mean(),
        2
    ),
    "%"
)

print(
    "Average absolute adaptive timing deviation:",
    round(
        research_validation_df[
            "Difference_Percentage_Adaptive"
        ].abs().mean(),
        2
    ),
    "%"
)

# ------------------------------------------------------------
# EXPORT REPORT
# ------------------------------------------------------------

research_validation_df.to_csv(
    "consolidated_research_validation.csv",
    index=False
)

print("\nConsolidated validation report saved.")
