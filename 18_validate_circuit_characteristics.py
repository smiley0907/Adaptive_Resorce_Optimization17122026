
# ============================================================
# CELL 18
# FILE NAME: 18_validate_circuit_characteristics.py
# PURPOSE: Validate generated circuits against paper values
# PAPER SECTION: Experimental Setup and Results
# ============================================================

import pandas as pd

# ------------------------------------------------------------
# REFERENCE VALUES REPORTED IN THE RESEARCH PAPER
# ------------------------------------------------------------

paper_reference = pd.DataFrame({
    "Qubits": [3, 5, 7, 9, 11],
    "Paper_Gate_Count": [22, 34, 46, 58, 70],
    "Paper_Circuit_Depth": [10, 10, 10, 10, 10]
})

# ------------------------------------------------------------
# ACTUAL VALUES FROM OUR GENERATED CIRCUITS
# ------------------------------------------------------------

validation_df = circuit_df.merge(
    paper_reference,
    on="Qubits",
    how="left"
)

# ------------------------------------------------------------
# COMPARE ACTUAL AND REPORTED VALUES
# ------------------------------------------------------------

validation_df["Gate_Count_Match"] = (
    validation_df["Gate_Count"]
    == validation_df["Paper_Gate_Count"]
)

validation_df["Depth_Match"] = (
    validation_df["Circuit_Depth"]
    == validation_df["Paper_Circuit_Depth"]
)

validation_df["Overall_Match"] = (
    validation_df["Gate_Count_Match"]
    & validation_df["Depth_Match"]
)

# ------------------------------------------------------------
# DISPLAY VALIDATION RESULTS
# ------------------------------------------------------------

print("=" * 75)
print("CIRCUIT CHARACTERISTICS VALIDATION")
print("=" * 75)

print(
    validation_df[
        [
            "Qubits",
            "Gate_Count",
            "Paper_Gate_Count",
            "Circuit_Depth",
            "Paper_Circuit_Depth",
            "Overall_Match"
        ]
    ].to_string(index=False)
)

print("\nValidation summary:")

print(
    "Matching workloads:",
    validation_df["Overall_Match"].sum(),
    "out of",
    len(validation_df)
)

print(
    "Mismatching workloads:",
    (~validation_df["Overall_Match"]).sum(),
    "out of",
    len(validation_df)
)

# ------------------------------------------------------------
# EXPORT VALIDATION RESULTS
# ------------------------------------------------------------

validation_df.to_csv(
    "circuit_characteristics_validation.csv",
    index=False
)

print("\nValidation report saved successfully.")
