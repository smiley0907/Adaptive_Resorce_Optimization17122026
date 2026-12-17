
# ============================================================
# CELL 11
# FILE NAME: 11_adaptive_execution.py
# PURPOSE: Execute workloads using selected CPU configurations
# PAPER SECTION: Proposed Adaptive Resource Optimization
# ============================================================

adaptive_records = []

# ------------------------------------------------------------
# EXECUTE EACH WORKLOAD USING ITS SELECTED RESOURCE
# ------------------------------------------------------------

for _, selection in selected_resources_df.iterrows():

    n_qubits = int(selection["Qubits"])

    selected_threads = int(
        selection["Selected_CPU_Threads"]
    )

    print(
        f"\nAdaptive execution: {n_qubits} qubits "
        f"using {selected_threads} CPU threads"
    )

    # --------------------------------------------------------
    # GET ORIGINAL GROVER CIRCUIT
    # --------------------------------------------------------

    circuit = grover_circuits[n_qubits]

    measured_circuit = circuit.copy()
    measured_circuit.measure_all()

    # --------------------------------------------------------
    # CONFIGURE SELECTED SIMULATOR
    # --------------------------------------------------------

    simulator = AerSimulator(
        method="statevector",
        max_parallel_threads=selected_threads
    )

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
    # FINAL EXECUTION-TIME MEASUREMENTS
    # --------------------------------------------------------

    execution_times = []

    for run in range(MEASUREMENT_RUNS):

        start_time = time.perf_counter()

        simulator.run(
            compiled_circuit,
            shots=SHOTS,
            seed_simulator=RANDOM_SEED + run + 200
        ).result()

        end_time = time.perf_counter()

        execution_times.append(
            end_time - start_time
        )

    # --------------------------------------------------------
    # STORE ADAPTIVE EXECUTION RESULTS
    # --------------------------------------------------------

    adaptive_records.append({

        "Qubits": n_qubits,

        "Selected_CPU_Threads": selected_threads,

        "Shots": SHOTS,

        "Execution_Times": execution_times

    })

    print(
        f"Completed {MEASUREMENT_RUNS} measured executions."
    )


# ------------------------------------------------------------
# CREATE ADAPTIVE RAW RESULTS DATAFRAME
# ------------------------------------------------------------

adaptive_raw_df = pd.DataFrame(adaptive_records)

# ------------------------------------------------------------
# DISPLAY EXECUTION STATUS
# ------------------------------------------------------------

print("\n" + "=" * 85)
print("ADAPTIVE EXECUTION COMPLETED")
print("=" * 85)

display(
    adaptive_raw_df[
        [
            "Qubits",
            "Selected_CPU_Threads",
            "Shots"
        ]
    ]
)

# ------------------------------------------------------------
# EXPORT RAW EXECUTION DATA
# ------------------------------------------------------------

adaptive_raw_df.to_pickle(
    "adaptive_execution_raw.pkl"
)

print("\nRaw adaptive execution data exported.")
print("File: adaptive_execution_raw.pkl")
