import csv
import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="kutty1703",  # Replace with your MySQL password
    database="tracker_analysis"
)
cursor = conn.cursor()

# Helper function to safely parse values
def parse(val):
    return val.strip() if val and val.strip() != '' else None

# Open the CSV file
with open("public_emdat_project.csv", encoding='utf-8') as file:
    reader = csv.DictReader(file)

    for row in reader:
        values = (
            parse(row.get("DisNo.")),
            parse(row.get("Year")),
            parse(row.get("Seq")),
            parse(row.get("Glide")),
            parse(row.get("Disaster Group")),
            parse(row.get("Disaster Subgroup")),
            parse(row.get("Disaster Type")),
            parse(row.get("Disaster Subtype")),
            parse(row.get("Disaster Subsubtype")),
            parse(row.get("Event Name")),
            parse(row.get("Country")),
            parse(row.get("ISO")),
            parse(row.get("Region")),
            parse(row.get("Continent")),
            parse(row.get("Location")),
            parse(row.get("Origin")),
            parse(row.get("Associated Dis")),
            parse(row.get("Associated Dis2")),
            parse(row.get("OFDA Response")),
            parse(row.get("Appeal")),
            parse(row.get("Declaration")),
            parse(row.get("Aid Contribution")),
            parse(row.get("Dis Mag Value")),
            parse(row.get("Dis Mag Scale")),
            parse(row.get("Latitude")),
            parse(row.get("Longitude")),
            parse(row.get("Local Time")),
            parse(row.get("Start Year")),
            parse(row.get("Start Month")),
            parse(row.get("Start Day")),
            parse(row.get("End Year")),
            parse(row.get("End Month")),
            parse(row.get("End Day")),
            parse(row.get("Total Deaths")),
            parse(row.get("No Injured")),
            parse(row.get("No Affected")),
            parse(row.get("No Homeless")),
            parse(row.get("Total Affected")),
            parse(row.get("Reconstruction Costs ('000 US$)")),
            parse(row.get("Insured Damages ('000 US$)")),
            parse(row.get("Total Damages ('000 US$)")),
            parse(row.get("CPI")),
            parse(row.get("Adm Level"))
        )

        sql = """
        INSERT INTO disasters (
            `DisNo.`, `Year`, `Seq`, `Glide`, `Disaster Group`, `Disaster Subgroup`, `Disaster Type`,
            `Disaster Subtype`, `Disaster Subsubtype`, `Event Name`, `Country`, `ISO`, `Region`, `Continent`,
            `Location`, `Origin`, `Associated Dis`, `Associated Dis2`, `OFDA Response`, `Appeal`, `Declaration`,
            `Aid Contribution`, `Dis Mag Value`, `Dis Mag Scale`, `Latitude`, `Longitude`, `Local Time`,
            `Start Year`, `Start Month`, `Start Day`, `End Year`, `End Month`, `End Day`, `Total Deaths`,
            `No Injured`, `No Affected`, `No Homeless`, `Total Affected`, `Reconstruction Costs ('000 US$)`,
            `Insured Damages ('000 US$)`, `Total Damages ('000 US$)`, `CPI`, `Adm Level`
        ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s,
                  %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """
        cursor.execute(sql, values)

conn.commit()
print("✅ All data inserted successfully.")
cursor.close()
conn.close()
