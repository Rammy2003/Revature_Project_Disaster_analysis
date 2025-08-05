import pandas as pd

try:
    df = pd.read_csv("public_emdat_project.csv", encoding='utf-8', skipinitialspace=True)
    print("✅ CSV loaded successfully.")
    print("\n🧾 Column names found in the CSV:\n")
    for col in df.columns:
        print(f"- {col}")
except FileNotFoundError:
    print("❌ File not found. Make sure it's in the same directory.")
except Exception as e:
    print("❌ Error while reading the CSV:", e)
