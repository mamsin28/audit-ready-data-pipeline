# /////////////////////////
import os
import pandas as pd
from io import StringIO
from pathlib import Path

file_name = "access_logs.csv"

text_structure = """
log_id,user_id,action,action_date
1,4,CREATE_USER,2026-01-02
2,4,CHANGE_ROLE,2026-01-03
3,1,EXPORT_REPORT,2026-01-04
"""

def text_to_csv(text_data, file_output_name):
    data = StringIO(text_data.strip())
    df = pd.read_csv(data)

    # Project root = parent folder of code-vareint
    project_root = Path(__file__).resolve().parent.parent

    output_folder = project_root / "data" / "raw"
    output_folder.mkdir(parents=True, exist_ok=True)

    output_path = output_folder / file_output_name

    df.to_csv(output_path, index=False)

    print("\nCSV file created successfully!")
    print(f"Location: {output_path}\n")
    print(df)

text_to_csv(text_structure, file_name)