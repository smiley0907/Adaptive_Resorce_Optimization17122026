
# ============================================================
# CELL 04
# FILE NAME: 04_grover_circuit_generation.py
# PURPOSE: Generate Grover quantum circuits
# PAPER SECTION: Experimental Setup - Workload Generation
# ============================================================

import numpy as np
from qiskit import QuantumCircuit

# ------------------------------------------------------------
# FUNCTION: Generate Grover Circuit
# ------------------------------------------------------------

def generate_grover_circuit(n_qubits):

    qc = QuantumCircuit(n_qubits)

    # Step 1: Initialize superposition
    qc.h(range(n_qubits))

    # Step 2: Calculate Grover iteration count
    iterations = max(
        1,
        int(np.floor((np.pi / 4) * np.sqrt(2 ** n_qubits)))
    )

    # Step 3: Apply Grover iterations
    for _ in range(iterations):

        # Oracle: Mark the all-ones state
        target = n_qubits - 1
        controls = list(range(n_qubits - 1))

        qc.h(target)
        qc.mcx(controls, target)
        qc.h(target)

        # Diffusion operator
        qc.h(range(n_qubits))
        qc.x(range(n_qubits))

        qc.h(target)
        qc.mcx(controls, target)
        qc.h(target)

        qc.x(range(n_qubits))
        qc.h(range(n_qubits))

    return qc, iterations


# ------------------------------------------------------------
# GENERATE GROVER WORKLOADS
# ------------------------------------------------------------

grover_circuits = {}
grover_iterations = {}

for n in QUBIT_CONFIGS:

    circuit, iteration_count = generate_grover_circuit(n)

    grover_circuits[n] = circuit
    grover_iterations[n] = iteration_count

    print(
        f"{n}-Qubit Circuit Generated | "
        f"Iterations: {iteration_count}"
    )


# ------------------------------------------------------------
# GENERATION SUMMARY
# ------------------------------------------------------------

print("\n" + "=" * 55)
print("GROVER CIRCUIT GENERATION SUMMARY")
print("=" * 55)

for n in QUBIT_CONFIGS:

    print(
        f"Qubits: {n:2d} | "
        f"Iterations: {grover_iterations[n]:2d} | "
        f"Operations: {grover_circuits[n].size()}"
    )

print("=" * 55)
print("All Grover circuits generated successfully.")
