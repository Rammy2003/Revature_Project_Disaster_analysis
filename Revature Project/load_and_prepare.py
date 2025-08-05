import pandas as pd
import os

# Load file from the full path
file_path = r"C:\Revature Project\public_emdat_project.csv"

if not os.path.exists(file_path):
    print(f"File '{file_path}' not found!")
    exit()

# Load the CSV
df = pd.read_csv(file_path)

# Rename columns to match expected keys
df = df.rename(columns={
    'Disaster Group': 'disaster_group',
    'Disaster Type': 'disaster_type',
    'Disaster Subtype': 'disaster_subtype',
    'Country': 'country',
    'Location': 'location',
    'Region': 'region',
    'Subregion': 'subregion',
    'Start Year': 'start_year',
    'Start Month': 'start_month',
    'Start Day': 'start_day',
    'End Year': 'end_year',
    'End Month': 'end_month',
    'End Day': 'end_day',
    'Total Deaths': 'total_deaths',
    'No. Injured': 'injured',
    'No. Homeless': 'homeless',
    'Total Affected': 'total_affected',
    "Reconstruction Costs ('000 US$)": 'reconstruction_costs',
    "Insured Damage ('000 US$)": 'insured_damage',
    "Total Damage ('000 US$)": 'total_damage',
})

# Check if required columns exist
expected_cols = [
    'disaster_group', 'disaster_type', 'disaster_subtype', 'country',
    'location', 'region', 'subregion',
    'start_year', 'start_month', 'start_day',
    'end_year', 'end_month', 'end_day',
    'total_deaths', 'injured', 'homeless', 'total_affected',
    'reconstruction_costs', 'insured_damage', 'total_damage'
]

missing_cols = [col for col in expected_cols if col not in df.columns]

if missing_cols:
    print("\n❌ Missing Columns:", missing_cols)
else:
    print("\n✅ All expected columns found!")

# Preview cleaned data
print("\nSample Cleaned Data:")
print(df[expected_cols].head())
