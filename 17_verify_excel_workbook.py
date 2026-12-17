
# ============================================================
# CELL 17
# FILE NAME: 17_verify_excel_workbook.py
# PURPOSE: Verify exported research results
# PAPER SECTION: Experimental Results and Reproducibility
# ============================================================

import os
import pandas as pd

output_file = "Adaptive_Quantum_Resource_Optimization_Results.xlsx"

if os.path.exists(output_file):

    excel_file = pd.ExcelFile(output_file)

    print("EXCEL WORKBOOK CREATED SUCCESSFULLY")
    print("-" * 55)

    print("File name:", output_file)
    print("File size:", round(os.path.getsize(output_file) / 1024, 2), "KB")

    print("\nAvailable worksheets:")

    for sheet in excel_file.sheet_names:
        print("-", sheet)

else:
    print("Workbook not found.")
    print("Please complete Cell 16 successfully first.")
