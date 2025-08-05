create database tracker_analysis;
use tracker_analysis;



DROP TABLE IF EXISTS disasters;

CREATE TABLE disasters (
    `DisNo.` VARCHAR(10),
    `Year` INT,
    `Seq` INT,
    `Glide` VARCHAR(20),
    `Disaster Group` VARCHAR(50),
    `Disaster Subgroup` VARCHAR(50),
    `Disaster Type` VARCHAR(50),
    `Disaster Subtype` VARCHAR(50),
    `Disaster Subsubtype` VARCHAR(50),
    `Event Name` VARCHAR(55),
    `Country` VARCHAR(100),
    `ISO` VARCHAR(10),
    `Region` VARCHAR(50),
    `Continent` VARCHAR(50),
    `Location` VARCHAR(25),
    `Origin` VARCHAR(50),
    `Associated Dis` VARCHAR(55),
    `Associated Dis2` VARCHAR(55),
    `OFDA Response` VARCHAR(10),
    `Appeal` VARCHAR(10),
    `Declaration` VARCHAR(10),
    `Aid Contribution` VARCHAR(10),
    `Dis Mag Value` FLOAT,
    `Dis Mag Scale` VARCHAR(50),
    `Latitude` FLOAT,
    `Longitude` FLOAT,
    `Local Time` VARCHAR(20),
    `Start Year` INT,
    `Start Month` INT,
    `Start Day` INT,
    `End Year` INT,
    `End Month` INT,
    `End Day` INT,
    `Total Deaths` INT,
    `No Injured` INT,
    `No Affected` INT,
    `No Homeless` INT,
    `Total Affected` INT,
    `Reconstruction Costs ('000 US$)` FLOAT,
    `Insured Damages ('000 US$)` FLOAT,
    `Total Damages ('000 US$)` FLOAT,
    `CPI` FLOAT,
    `Adm Level` INT
);

ALTER TABLE disasters
MODIFY Location TEXT;

ALTER TABLE disasters
MODIFY `Event Name` TEXT;

ALTER TABLE disasters
MODIFY `Origin` TEXT;

ALTER TABLE disasters MODIFY `Disaster Type` TEXT;
ALTER TABLE disasters MODIFY `Disaster Subtype` TEXT;
ALTER TABLE disasters MODIFY `Disaster Subsubtype` TEXT;
ALTER TABLE disasters MODIFY `Associated Dis` TEXT;
ALTER TABLE disasters MODIFY `Glide` TEXT;

-- Check total rows
SELECT COUNT(*) FROM disasters;

-- View sample rows
SELECT * FROM disasters LIMIT 10;

-- Check for NULLs or anomalies
SELECT * FROM disasters WHERE `Country` IS NULL OR `Year` IS NULL;
-- Top 5 Countries by Total Disasters

SELECT Country, COUNT(*) AS disaster_count
FROM disasters
GROUP BY Country
ORDER BY disaster_count DESC;

-- Years with Highest Number of Disasters
SELECT Year, COUNT(*) AS number_of_disasters
FROM disasters
GROUP BY Year
ORDER BY number_of_disasters DESC
LIMIT 10;

SELECT * FROM disasters
WHERE Country = 'India' AND Year >= 2000;






