"""
Quick Data Assessment Script
Check what IPEDS files we have and what we need
"""
import pandas as pd
from pathlib import Path

# Check what files we have
raw_dir = Path(r"d:\Dashboard projects\IPEDS_Analysis\data\raw")
files = list(raw_dir.glob("*"))

print("Files in raw data directory:")
print("=" * 40)
for file in files:
    size_mb = file.stat().st_size / (1024 * 1024)
    print(f"{file.name:25} {size_mb:8.1f} MB")

print("\nAnalyzing file contents...")
print("=" * 40)

# Check SFAV file
try:
    sfav = pd.read_csv(raw_dir / "sfav2223.csv", nrows=5)
    print(f"SFAV2223: {len(sfav.columns)} columns, sample columns: {list(sfav.columns[:5])}")
except Exception as e:
    print(f"Error reading SFAV: {e}")

# Check national file
try:
    national = pd.read_excel(raw_dir / "national_M2024_dl.xlsx", nrows=5)
    print(f"National file: {len(national.columns)} columns")
    print(f"Sample columns: {list(national.columns[:8])}")
    
    # Check if this might be DRVIC data
    cost_vars = ['CINDON', 'CINSON', 'COTSON', 'TUFEYR3', 'UNITID']
    has_cost_vars = [var for var in cost_vars if var in national.columns]
    if has_cost_vars:
        print(f"*** FOUND COST VARIABLES: {has_cost_vars}")
        print("*** This might be the DRVIC2023 data we need!")
    
except Exception as e:
    print(f"Error reading national file: {e}")

# Check HD dictionary
try:
    hd_dict = pd.read_excel(raw_dir / "HD2023_dict.xlsx", nrows=5)
    print(f"HD Dictionary: {len(hd_dict.columns)} columns")
except Exception as e:
    print(f"Error reading HD dict: {e}")

print("\nWhat we still need:")
print("=" * 40)

needed_files = []

# Check for DRVIC2023 (cost data)
drvic_files = list(raw_dir.glob("*drvic*")) + list(raw_dir.glob("*DRVIC*"))
if not drvic_files:
    needed_files.append("DRVIC2023.xlsx - Cost of attendance data")

# Check for HD2023 (institutional directory) 
hd_data_files = [f for f in raw_dir.glob("*hd2023*") if "dict" not in f.name.lower()]
hd_data_files += [f for f in raw_dir.glob("*HD2023*") if "dict" not in f.name.lower()]
if not hd_data_files:
    needed_files.append("HD2023.xlsx - Institutional directory data")

if needed_files:
    for file in needed_files:
        print(f"❌ MISSING: {file}")
else:
    print("✅ All required files appear to be present!")

print("\nNext steps:")
if needed_files:
    print("1. Download missing files from IPEDS Data Center")
    print("2. URL: https://nces.ed.gov/ipeds/datacenter/DataFiles.aspx")
else:
    print("1. Run validation script to confirm data quality")
    print("2. Proceed with data preparation pipeline")