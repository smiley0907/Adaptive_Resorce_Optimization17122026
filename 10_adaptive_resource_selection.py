
# ============================================================
# CELL 10
# FILE NAME: 10_adaptive_resource_selection.py
# PURPOSE: Select the best CPU configuration per workload
# PAPER SECTION: Adaptive Resource Selection
# ============================================================

import pandas as pd

# ------------------------------------------------------------
# SELECT CONFIGURATION WITH LOWEST MEDIAN EXECUTION TIME
# ------------------------------------------------------------

selected_resources = []

for n_qubits in QUBIT_CONFIGS:

    workload_candidates = candidate_results_df[
        candidate_results_df["Qubits"] == n_qubits
    ]

    # Find candidate with minimum median execution time
    best_candidate = workload_candidates.loc[
        workload_candidates["Median_Time_sec"].idxmin()
    ]

    selected_resources.append({

        "Qubits": n_qubits,

        "Selected_CPU_Threads": int(
            best_candidate["CPU_Threads"]
        ),

        "Selected_Median_Time_sec": float(
            best_candidate["Median_Time_sec"]
        )

    })


# ------------------------------------------------------------
# CREATE RESOURCE SELECTION DATAFRAME
# ------------------------------------------------------------

selected_resources_df = pd.DataFrame(
    selected_resources
)

# ------------------------------------------------------------
# ADD ARS INFORMATION
# ------------------------------------------------------------

selected_resources_df = selected_resources_df.merge(
    ars_df[["Qubits", "ARS"]],
    on="Qubits",
    how="left"
)

# ------------------------------------------------------------
# DISPLAY SELECTED RESOURCES
# ------------------------------------------------------------

print("=" * 85)
print("ADAPTIVE RESOURCE SELECTION RESULTS")
print("=" * 85)

display(
    selected_resources_df.round(6)
)

# ------------------------------------------------------------
# EXPORT SELECTION RESULTS
# ------------------------------------------------------------

selected_resources_df.to_csv(
    "selected_adaptive_resources.csv",
    index=False
)

print("\nAdaptive resource selection completed.")
print("File: selected_adaptive_resources.csv")
