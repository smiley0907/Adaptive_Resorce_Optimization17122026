
# ============================================================
# CELL 15
# FILE NAME: 15_performance_visualization.py
# PURPOSE: Generate performance comparison graphs
# PAPER SECTION: Results and Discussion
# ============================================================

import matplotlib.pyplot as plt
import numpy as np

# ------------------------------------------------------------
# GRAPH 1: STATIC VS ADAPTIVE EXECUTION TIME
# ------------------------------------------------------------

qubits = improvement_df["Qubits"].astype(str)

static_times = improvement_df[
    "Static_Median_Time_sec"
]

adaptive_times = improvement_df[
    "Adaptive_Median_Time_sec"
]

x = np.arange(len(qubits))
width = 0.35

plt.figure(figsize=(10, 6))

plt.bar(
    x - width / 2,
    static_times,
    width,
    label="Static Allocation"
)

plt.bar(
    x + width / 2,
    adaptive_times,
    width,
    label="Adaptive Allocation"
)

plt.xlabel("Number of Qubits")
plt.ylabel("Median Execution Time (seconds)")
plt.title("Static vs Adaptive Execution Time")

plt.xticks(x, qubits)
plt.legend()
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    "graph_01_execution_time_comparison.png",
    dpi=300
)

plt.show()


# ------------------------------------------------------------
# GRAPH 2: WORKLOAD-WISE PERFORMANCE IMPROVEMENT
# ------------------------------------------------------------

improvements = improvement_df[
    "Improvement_Percent"
]

plt.figure(figsize=(10, 6))

plt.bar(
    qubits,
    improvements
)

plt.axhline(
    y=0,
    linestyle="--"
)

plt.xlabel("Number of Qubits")
plt.ylabel("Execution-Time Improvement (%)")
plt.title("Workload-Wise Adaptive Performance Improvement")

plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    "graph_02_performance_improvement.png",
    dpi=300
)

plt.show()


# ------------------------------------------------------------
# GRAPH 3: STATIC VS ADAPTIVE CPU THREAD ALLOCATION
# ------------------------------------------------------------

static_threads = improvement_df[
    "Static_CPU_Threads"
]

adaptive_threads = improvement_df[
    "Selected_CPU_Threads"
]

plt.figure(figsize=(10, 6))

plt.bar(
    x - width / 2,
    static_threads,
    width,
    label="Static Allocation"
)

plt.bar(
    x + width / 2,
    adaptive_threads,
    width,
    label="Adaptive Allocation"
)

plt.xlabel("Number of Qubits")
plt.ylabel("CPU Threads")
plt.title("Static vs Adaptive CPU Resource Allocation")

plt.xticks(x, qubits)
plt.legend()
plt.grid(axis="y", alpha=0.3)

plt.tight_layout()

plt.savefig(
    "graph_03_cpu_thread_allocation.png",
    dpi=300
)

plt.show()


# ------------------------------------------------------------
# COMPLETION MESSAGE
# ------------------------------------------------------------

print("\nAll performance graphs generated successfully.")

print("1. graph_01_execution_time_comparison.png")
print("2. graph_02_performance_improvement.png")
print("3. graph_03_cpu_thread_allocation.png")
