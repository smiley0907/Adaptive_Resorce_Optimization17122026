
# ============================================================
# CELL 13
# FILE NAME: 13_performance_comparison.py
# PURPOSE: Compare static and adaptive execution performance
# PAPER SECTION: Performance Evaluation
# ============================================================

import pandas as pd

# ------------------------------------------------------------
# EXTRACT BASELINE RESULTS
# ------------------------------------------------------------

baseline_comparison = baseline_results_df[
    [
        "Qubits",
        "CPU_Threads",
        "Median_Time_sec",
        "Mean_Time_sec",
        "Std_Time_sec"
    ]
].copy()

baseline_comparison = baseline_comparison.rename(
    columns={
        "CPU_Threads": "Static_CPU_Threads",
        "Median_Time_sec": "Static_Median_Time_sec",
        "Mean_Time_sec": "Static_Mean_Time_sec",
        "Std_Time_sec": "Static_Std_Time_sec"
    }
)

# ------------------------------------------------------------
# EXTRACT ADAPTIVE RESULTS
# ------------------------------------------------------------

adaptive_comparison = adaptive_results_df[
    [
        "Qubits",
        "Selected_CPU_Threads",
        "Median_Time_sec",
        "Mean_Time_sec",
        "Std_Time_sec"
    ]
].copy()

adaptive_comparison = adaptive_comparison.rename(
    columns={
        "Median_Time_sec": "Adaptive_Median_Time_sec",
        "Mean_Time_sec": "Adaptive_Mean_Time_sec",
        "Std_Time_sec": "Adaptive_Std_Time_sec"
    }
)

# ------------------------------------------------------------
# MERGE BOTH RESULTS
# ------------------------------------------------------------

performance_comparison_df = pd.merge(
    baseline_comparison,
    adaptive_comparison,
    on="Qubits",
    how="inner"
)

# ------------------------------------------------------------
# ADD WORKLOAD CHARACTERISTICS
# ------------------------------------------------------------

performance_comparison_df = performance_comparison_df.merge(
    ars_df[
        [
            "Qubits",
            "Gate_Count",
            "Circuit_Depth",
            "ARS"
        ]
    ],
    on="Qubits",
    how="left"
)

# ------------------------------------------------------------
# ARRANGE OUTPUT COLUMNS
# ------------------------------------------------------------

performance_comparison_df = performance_comparison_df[
    [
        "Qubits",
        "Gate_Count",
        "Circuit_Depth",
        "ARS",
        "Static_CPU_Threads",
        "Selected_CPU_Threads",
        "Static_Median_Time_sec",
        "Adaptive_Median_Time_sec",
        "Static_Mean_Time_sec",
        "Adaptive_Mean_Time_sec",
        "Static_Std_Time_sec",
        "Adaptive_Std_Time_sec"
    ]
]

# ------------------------------------------------------------
# DISPLAY PERFORMANCE COMPARISON
# ------------------------------------------------------------

print("=" * 100)
print("STATIC VS ADAPTIVE PERFORMANCE COMPARISON")
print("=" * 100)

display(
    performance_comparison_df.round(6)
)

# ------------------------------------------------------------
# EXPORT COMPARISON RESULTS
# ------------------------------------------------------------

performance_comparison_df.to_csv(
    "static_vs_adaptive_comparison.csv",
    index=False
)

print("\nPerformance comparison completed.")
print("File: static_vs_adaptive_comparison.csv")
