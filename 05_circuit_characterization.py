
# ============================================================
# CELL 05
# FILE NAME: 05_circuit_characterization.py
# PURPOSE: Analyze Grover circuit characteristics
# PAPER SECTION: Experimental Setup - Workload Characterization
# ============================================================

import pandas as pd

# ------------------------------------------------------------
# INITIALIZE CHARACTERIZATION DATASET
# ------------------------------------------------------------

circuit_records = []

# ------------------------------------------------------------
# ANALYZE EACH GROVER CIRCUIT
# ------------------------------------------------------------

for n_qubits, circuit in grover_circuits.items():

    # Count quantum gates
    gate_count = sum(
        count
        for gate, count in circuit.count_ops().items()
        if gate not in ["barrier", "measure"]
    )

    # Calculate circuit depth
    circuit_depth = circuit.depth()

    # Retrieve Grover iteration count
    iterations = grover_iterations[n_qubits]

    # Store workload characteristics
    circuit_records.append({

        "Qubits": n_qubits,

        "Gate_Count": gate_count,

        "Circuit_Depth": circuit_depth,

        "Grover_Iterations": iterations

    })


# ------------------------------------------------------------
# CREATE CHARACTERIZATION DATAFRAME
# ------------------------------------------------------------

circuit_df = pd.DataFrame(circuit_records)

# ------------------------------------------------------------
# DISPLAY CHARACTERIZATION RESULTS
# ------------------------------------------------------------

print("=" * 70)
print("GROVER CIRCUIT CHARACTERIZATION")
print("=" * 70)

display(circuit_df)

# ------------------------------------------------------------
# EXPORT CHARACTERIZATION DATASET
# ------------------------------------------------------------

circuit_df.to_csv(
    "circuit_characterization.csv",
    index=False
)

print("\nCharacterization dataset exported successfully.")
print("File: circuit_characterization.csv")
