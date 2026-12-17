
# ============================================================
# CELL 03
# FILE NAME: 03_experiment_configuration.py
# PURPOSE: Configure experimental parameters
# PAPER SECTION: Experimental Setup
# ============================================================

# Grover workload configurations
QUBIT_CONFIGS = [3, 5, 7, 9, 11]

# Quantum simulation configuration
SHOTS = 1024

# Execution configuration
WARMUP_RUNS = 2
MEASUREMENT_RUNS = 10

# Baseline resource allocation
BASELINE_THREADS = 4

# Adaptive resource candidates
ADAPTIVE_CANDIDATES = [2, 4]

# Reproducibility
RANDOM_SEED = 42

# Display experimental configuration
print("=" * 55)
print("EXPERIMENT CONFIGURATION")
print("=" * 55)

print("Grover Workloads       :", QUBIT_CONFIGS)
print("Number of Shots        :", SHOTS)
print("Warm-up Runs           :", WARMUP_RUNS)
print("Measurement Runs       :", MEASUREMENT_RUNS)
print("Baseline CPU Threads   :", BASELINE_THREADS)
print("Adaptive CPU Candidates:", ADAPTIVE_CANDIDATES)
print("Random Seed            :", RANDOM_SEED)

print("=" * 55)
print("Configuration completed successfully.")
