
# ============================================================
# CELL 16
# FILE NAME: 16_export_research_results.py
# PURPOSE: Export all experimental datasets into Excel
# PAPER SECTION: Experimental Results and Reproducibility
# ============================================================

import pandas as pd
import os

# ------------------------------------------------------------
# CREATE EXCEL WORKBOOK
# ------------------------------------------------------------

output_file = "Adaptive_Quantum_Resource_Optimization_Results.xlsx"

# ------------------------------------------------------------
# EXPORT DATASETS INTO SEPARATE SHEETS
# ------------------------------------------------------------

with pd.ExcelWriter(
    output_file,
    engine="openpyxl"
) as writer:

    # Circuit characteristics
    circuit_df.to_excel(
        writer,
        sheet_name="Circuit_Characteristics",
        index=False
    )

    # Adaptive Resource Score
    ars_df.to_excel(
        writer,
        sheet_name="ARS_Results",
        index=False
    )

    # Baseline measurements
    baseline_results_df.to_excel(
        writer,
        sheet_name="Baseline_Results",
        index=False
    )

    # Candidate resource evaluation
    candidate_results_df.drop(
        columns=["Execution_Times"]
    ).to_excel(
        writer,
        sheet_name="Candidate_Evaluation",
        index=False
    )

    # Selected adaptive resources
    selected_resources_df.to_excel(
        writer,
        sheet_name="Selected_Resources",
        index=False
    )

    # Final adaptive measurements
    adaptive_results_df.to_excel(
        writer,
        sheet_name="Adaptive_Results",
        index=False
    )

    # Static vs adaptive comparison
    performance_comparison_df.to_excel(
        writer,
        sheet_name="Performance_Comparison",
        index=False
    )

    # Performance improvement
    improvement_df.to_excel(
        writer,
        sheet_name="Improvement_Results",
        index=False
    )

# ------------------------------------------------------------
# VERIFY OUTPUT FILE
# ------------------------------------------------------------

if os.path.exists(output_file):

    file_size = os.path.getsize(output_file) / 1024

    print("=" * 85)
    print("RESEARCH RESULTS EXPORTED SUCCESSFULLY")
    print("=" * 85)

    print(f"File: {output_file}")
    print(f"File size: {file_size:.2f} KB")

else:

    print("Excel export failed. Please check the output path.")
