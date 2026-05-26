import os
import pandas as pd
from io import StringIO

def text_to_csv(text_structure, output_file):
    data = StringIO(text_structure.strip())
    df = pd.read_csv(data)

    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    df.to_csv(output_file, index=False)

    print(f"CSV file '{output_file}' created successfully!")
    print(df)

# # # Example usage
# # text_structure = """
# # request_id,request_date,user_id,amount,vendor,status
# # 1001,2026-01-03,1,1200,Vendor A,Approved
# # 1002,2026-01-04,1,9500,Vendor B,Pending
# # 1003,2026-01-05,2,15000,Vendor A,Approved
# # """

# # Example usage
# text_structure = """
# request_id,request_date,user_id,amount,vendor,status
# 1001,2026-01-03,1,1200,Vendor A,Approved
# 1002,2026-01-04,1,9500,Vendor B,Pending
# 1003,2026-01-05,2,15000,Vendor A,Approved
# """

text_structure = """
approval_id,request_id,approver_id,approval_date,approval_status
501,1001,2,2026-01-04,Approved
502,1003,1,2026-01-05,Approved
"""

text_to_csv(text_structure, "data/raw/approvals.csv")