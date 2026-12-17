
# ============================================================
# CELL 08
# FILE NAME: 08_adaptive_resource_score.py
# PURPOSE: Calculate Adaptive Resource Score (ARS)
# PAPER SECTION: Adaptive Resource Score
# ============================================================

import numpy as np
import pandas as pd

# ------------------------------------------------------------
# ARS WEIGHTS AS SPECIFIED IN THE PAPER
# ------------------------------------------------------------

WEIGHT_QUBITS = 0.40
WEIGHT_GATES = 0.30
WEIGHT_DEPTH = 0.30

# ------------------------------------------------------------
# COPY CIRCUIT CHARACTERIZATION DATA
# ------------------------------------------------------------

ars_df = circuit_df.copy()

# ------------------------------------------------------------
# MIN-MAX NORMALIZATION FUNCTION
# ------------------------------------------------------------

def min_max_normalize(series):

    minimum = series.min()
    maximum = series.max()

    if maximum == minimum:
        return pd.Series(
            0.0,
            index=series.index
        )

    return (series - minimum) / (maximum - minimum)


# ------------------------------------------------------------
# NORMALIZE WORKLOAD CHARACTERISTICS
# ------------------------------------------------------------

ars_df["Qubits_Normalized"] = min_max_normalize(
    ars_df["Qubits"]
)

ars_df["Gates_Normalized"] = min_max_normalize(
    ars_df["Gate_Count"]
)

ars_df["Depth_Normalized"] = min_max_normalize(
    ars_df["Circuit_Depth"]
)

# ------------------------------------------------------------
# CALCULATE ADAPTIVE RESOURCE SCORE
# ------------------------------------------------------------

ars_df["ARS"] = (

    WEIGHT_QUBITS * ars_df["Qubits_Normalized"]

    + WEIGHT_GATES * ars_df["Gates_Normalized"]

    + WEIGHT_DEPTH * ars_df["Depth_Normalized"]

)

# ------------------------------------------------------------
# DISPLAY ARS RESULTS
# ------------------------------------------------------------

print("=" * 85)
print("ADAPTIVE RESOURCE SCORE RESULTS")
print("=" * 85)

display(
    ars_df[
        [
            "Qubits",
            "Gate_Count",
            "Circuit_Depth",
            "Qubits_Normalized",
            "Gates_Normalized",
            "Depth_Normalized",
            "ARS"
        ]
    ].round(4)
)

# ------------------------------------------------------------
# EXPORT ARS RESULTS
# ------------------------------------------------------------

ars_df.to_csv(
    "adaptive_resource_score.csv",
    index=False
)

print("\nARS calculation completed.")
print("File: adaptive_resource_score.csv")
