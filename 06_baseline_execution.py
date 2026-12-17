
# ============================================================
# CELL 06
# FILE NAME: 06_baseline_execution.py
# PURPOSE: Execute Grover workloads using fixed CPU allocation
# PAPER SECTION: Baseline Static Resource Allocation
# ============================================================

import time
import pandas as pd

from qiskit import transpile
from qiskit_aer import AerSimulator

# ------------------------------------------------------------
# INITIALIZE BASELINE DATASET
# ------------------------------------------------------------

baseline_records = []

# ------------------------------------------------------------
# EXECUTE EACH GROVER WORKLOAD
# ------------------------------------------------------------

for n_qubits, circuit in grover_circuits.items():

    print(f"\nExecuting {n_qubits}-qubit workload")

    # Configure simulator with fixed CPU threads
    simulator = AerSimulator(
        method="statevector",
        max_parallel_threads=BASELINE_THREADS
    )

    # Add measurement operations
    measured_circuit = circuit.copy()
    measured_circuit.measure_all()

    # Transpile circuit
    compiled_circuit = transpile(
        measured_circuit,
        simulator,
        optimization_level=0,
        seed_transpiler=RANDOM_SEED
    )

    # --------------------------------------------------------
    # WARM-UP EXECUTIONS
    # --------------------------------------------------------

    for warmup in range(WARMUP_RUNS):

        simulator.run(
            compiled_circuit,
            shots=SHOTS,
            seed_simulator=RANDOM_SEED + warmup
        ).result()

    # --------------------------------------------------------
    # MEASUREMENT EXECUTIONS
    # --------------------------------------------------------

    execution_times = []

    for run in range(MEASUREMENT_RUNS):

        start_time = time.perf_counter()

        result = simulator.run(
            compiled_circuit,
            shots=SHOTS,
            seed_simulator=RANDOM_SEED + run + 100
        ).result()

        end_time = time.perf_counter()

        elapsed_time = end_time - start_time

        execution_times.append(elapsed_time)

        print(
            f"Run {run + 1:02d}: "
            f"{elapsed_time:.6f} seconds"
        )

    # --------------------------------------------------------
    # STORE BASELINE MEASUREMENTS
    # --------------------------------------------------------

    baseline_records.append({

        "Qubits": n_qubits,

        "CPU_Threads": BASELINE_THREADS,

        "Shots": SHOTS,

        "Execution_Times": execution_times

    })

    print(
        f"Completed {n_qubits}-qubit workload."
    )


# ------------------------------------------------------------
# CREATE BASELINE DATAFRAME
# ------------------------------------------------------------

baseline_raw_df = pd.DataFrame(baseline_records)

print("\nBaseline execution completed successfully.")

display(baseline_raw_df)
