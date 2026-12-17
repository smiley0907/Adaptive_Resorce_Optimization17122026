
# ============================================================
# CELL 12
# FILE NAME: 12_adaptive_results.py
# PURPOSE: Calculate adaptive execution statistics
# PAPER SECTION: Adaptive Resource Optimization Results
# ============================================================

import numpy as np
import pandas as pd

# ------------------------------------------------------------
# INITIALIZE ADAPTIVE STATISTICS
# ------------------------------------------------------------

adaptive_summary = []

# ------------------------------------------------------------
# CALCULATE STATISTICS FOR EACH WORKLOAD
# ------------------------------------------------------------

for _, row in adaptive_raw_df.iterrows():

    execution_times = np.array(
        row["Execution_Times"],
        dtype=float
    )

    adaptive_summary.append({

        "Qubits": int(row["Qubits"]),

        "Selected_CPU_Threads": int(
            row["Selected_CPU_Threads"]
        ),

        "Shots": int(row["Shots"]),

        "Measurement_Runs": len(execution_times),

        "Median_Time_sec": float(
            np.median(execution_times)
        ),

        "Mean_Time_sec": float(
            np.mean(execution_times)
        ),

        "Std_Time_sec": float(
            np.std(execution_times, ddof=1)
        ),

        "Min_Time_sec": float(
            np.min(execution_times)
        ),

        "Max_Time_sec": float(
            np.max(execution_times)
        )

    })


# ------------------------------------------------------------
# CREATE ADAPTIVE RESULTS DATAFRAME
# ------------------------------------------------------------

adaptive_results_df = pd.DataFrame(
    adaptive_summary
)

# ------------------------------------------------------------
# ADD CIRCUIT CHARACTERISTICS AND ARS
# ------------------------------------------------------------

adaptive_results_df = adaptive_results_df.merge(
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
# DISPLAY ADAPTIVE RESULTS
# ------------------------------------------------------------

print("=" * 85)
print("ADAPTIVE RESOURCE OPTIMIZATION RESULTS")
print("=" * 85)

display(
    adaptive_results_df.round(6)
)

# ------------------------------------------------------------
# EXPORT ADAPTIVE RESULTS
# ------------------------------------------------------------

adaptive_results_df.to_csv(
    "adaptive_results.csv",
    index=False
)

print("\nAdaptive statistical analysis completed.")
print("File: adaptive_results.csv")
