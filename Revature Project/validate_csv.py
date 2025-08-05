import csv

csv_path = 'public_emdat_project.csv'  # Use full path if needed

expected_columns = 46
invalid_rows = []

with open(csv_path, mode='r', encoding='utf-8') as file:
    reader = csv.reader(file)
    header = next(reader)

    if len(header) != expected_columns:
        print(f"❌ Header column count is {len(header)}, expected {expected_columns}")
    else:
        print(f"✅ Header has {len(header)} columns")

    row_number = 1
    for row in reader:
        row_number += 1
        if len(row) != expected_columns:
            invalid_rows.append((row_number, len(row), row))

if invalid_rows:
    print(f"\n❌ Found {len(invalid_rows)} invalid row(s):")
    for row_info in invalid_rows[:10]:  # Show only first 10 for brevity
        print(f"  → Row {row_info[0]} has {row_info[1]} columns")
else:
    print("\n✅ All rows have correct number of columns!")
