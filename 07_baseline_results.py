
# ============================================================
# CELL 07
# FILE NAME: 07_baseline_results.py
# PURPOSE: Calculate baseline execution statistics
# PAPER SECTION: Baseline Static Resource Allocation
# ============================================================

import numpy as np
import pandas as pd

# ------------------------------------------------------------
# INITIALIZE BASELINE STATISTICS
# ------------------------------------------------------------

baseline_summary = []

# ------------------------------------------------------------
# CALCULATE STATISTICS FOR EACH WORKLOAD
# ------------------------------------------------------------

for _, row in baseline_raw_df.iterrows():

    execution_times = np.array(row["Execution_Times"])

    baseline_summary.append({

        "Qubits": row["Qubits"],

        "CPU_Threads": row["CPU_Threads"],

        "Shots": row["Shots"],

        "Measurement_Runs": len(execution_times),

        "Median_Time_sec": np.median(execution_times),

        "Mean_Time_sec": np.mean(execution_times),

        "Std_Time_sec": np.std(
            execution_times,
            ddof=1
        ),

        "Min_Time_sec": np.min(execution_times),

        "Max_Time_sec": np.max(execution_times)

    })


# ------------------------------------------------------------
# CREATE BASELINE RESULTS DATAFRAME
# ------------------------------------------------------------

baseline_results_df = pd.DataFrame(baseline_summary)

# ------------------------------------------------------------
# DISPLAY BASELINE RESULTS
# ------------------------------------------------------------

print("=" * 85)
print("BASELINE STATIC RESOURCE ALLOCATION RESULTS")
print("=" * 85)

display(
    baseline_results_df.round(6)
)

# ------------------------------------------------------------
# EXPORT BASELINE RESULTS
# ------------------------------------------------------------

baseline_results_df.to_csv(
    "baseline_results.csv",
    index=False
)

print("\nBaseline results exported successfully.")
print("File: baseline_results.csv")
