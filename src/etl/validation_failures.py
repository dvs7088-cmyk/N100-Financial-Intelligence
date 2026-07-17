import os
import pandas as pd

# Create output folder if it doesn't exist
os.makedirs("output", exist_ok=True)

# Columns for validation report
columns = [
    "file_name",
    "table_name",
    "rule_id",
    "severity",
    "issue",
    "row_number"
]

# Create empty DataFrame
df = pd.DataFrame(columns=columns)

# Save CSV
df.to_csv("output/validation_failures.csv", index=False)

print("Validation Failures Report Created Successfully!")
print("File saved at: output/validation_failures.csv")
