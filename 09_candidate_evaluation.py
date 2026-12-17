
# ============================================================
# CELL 09
# FILE NAME: 09_candidate_evaluation.py
# PURPOSE: Evaluate candidate CPU thread configurations
# PAPER SECTION: Adaptive Resource Selection
# ============================================================

candidate_records = []

# ------------------------------------------------------------
# EVALUATE EACH WORKLOAD
# ------------------------------------------------------------

for n_qubits, circuit in grover_circuits.items():

    print(f"\nEvaluating {n_qubits}-qubit workload")

    measured_circuit = circuit.copy()
    measured_circuit.measure_all()

    # --------------------------------------------------------
    # TEST EACH CANDIDATE CPU CONFIGURATION
    # --------------------------------------------------------

    for cpu_threads in ADAPTIVE_CANDIDATES:

        print(f"Testing {cpu_threads} CPU threads")

        simulator = AerSimulator(
            method="statevector",
            max_parallel_threads=cpu_threads
        )

        compiled_circuit = transpile(
            measured_circuit,
            simulator,
            optimization_level=0,
            seed_transpiler=RANDOM_SEED
        )

        # ----------------------------------------------------
        # WARM-UP EXECUTIONS
        # ----------------------------------------------------

        for warmup in range(WARMUP_RUNS):

            simulator.run(
                compiled_circuit,
                shots=SHOTS,
                seed_simulator=RANDOM_SEED + warmup
            ).result()

        # ----------------------------------------------------
        # MEASURE EXECUTION TIMES
        # ----------------------------------------------------

        execution_times = []

        for run in range(MEASUREMENT_RUNS):

            start_time = time.perf_counter()

            simulator.run(
                compiled_circuit,
                shots=SHOTS,
                seed_simulator=RANDOM_SEED + run + 100
            ).result()

            end_time = time.perf_counter()

            execution_times.append(
                end_time - start_time
            )

        # ----------------------------------------------------
        # STORE CANDIDATE RESULTS
        # ----------------------------------------------------

        candidate_records.append({

            "Qubits": n_qubits,

            "CPU_Threads": cpu_threads,

            "Execution_Times": execution_times,

            "Median_Time_sec": np.median(execution_times),

            "Mean_Time_sec": np.mean(execution_times),

            "Std_Time_sec": np.std(
                execution_times,
                ddof=1
            )

        })

        print(
            f"Median execution time: "
            f"{np.median(execution_times):.6f} seconds"
        )


# ------------------------------------------------------------
# CREATE CANDIDATE RESULTS DATAFRAME
# ------------------------------------------------------------

candidate_results_df = pd.DataFrame(candidate_records)

# ------------------------------------------------------------
# DISPLAY RESULTS
# ------------------------------------------------------------

print("\n" + "=" * 85)
print("CANDIDATE RESOURCE EVALUATION RESULTS")
print("=" * 85)

display(
    candidate_results_df[
        [
            "Qubits",
            "CPU_Threads",
            "Median_Time_sec",
            "Mean_Time_sec",
            "Std_Time_sec"
        ]
    ].round(6)
)

# ------------------------------------------------------------
# EXPORT RESULTS
# ------------------------------------------------------------

candidate_results_df.to_csv(
    "candidate_resource_evaluation.csv",
    index=False
)

print("\nCandidate evaluation completed.")
print("File: candidate_resource_evaluation.csv")
