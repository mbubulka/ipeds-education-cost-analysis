"""
Updated Data Validation for CSV Files
Validates DRVIC2023 and HD2023 CSV files
"""
import pandas as pd
from pathlib import Path

def main():
    print("IPEDS Data Validation - Quick Check")
    print("=" * 50)
    
    raw_dir = Path("data/raw")
    
    # Check DRVIC2023 (cost data)
    print("1. DRVIC2023 (Cost Data)")
    print("-" * 30)
    
    drvic_path = raw_dir / "DRVIC2023" / "drvic2023.csv"
    if drvic_path.exists():
        df = pd.read_csv(drvic_path)
        print(f"✅ Loaded: {len(df)} institutions, {len(df.columns)} variables")
        
        # Check key cost variables
        cost_vars = ['TUFEYR0', 'TUFEYR1', 'TUFEYR2', 'TUFEYR3', 
                    'CINDON', 'CINSON', 'COTSON', 'CINDOFF', 'CINSOFF', 
                    'COTSOFF', 'CINDFAM', 'CINSFAM', 'COTSFAM']
        
        found_vars = [var for var in cost_vars if var in df.columns]
        missing_vars = [var for var in cost_vars if var not in df.columns]
        
        print(f"✅ Found {len(found_vars)}/13 cost variables")
        if missing_vars:
            print(f"❌ Missing: {missing_vars}")
        
        # Check tuition data quality
        tuition_2024 = df['TUFEYR3'].dropna()
        if len(tuition_2024) > 0:
            print(f"✅ Tuition 2023-24: {len(tuition_2024)} institutions")
            print(f"   Range: ${tuition_2024.min():,.0f} - ${tuition_2024.max():,.0f}")
            print(f"   Mean: ${tuition_2024.mean():,.0f}")
        
    else:
        print("❌ DRVIC2023 file not found")
    
    print()
    
    # Check HD2023 (institutional directory) 
    print("2. HD2023 (Institutional Directory)")
    print("-" * 30)
    
    hd_path = raw_dir / "HD2023" / "HD2023.csv"
    if hd_path.exists():
        df = pd.read_csv(hd_path)
        print(f"✅ Loaded: {len(df)} institutions, {len(df.columns)} variables")
        
        # Check key variables
        key_vars = ['UNITID', 'INSTNM', 'STABBR', 'SECTOR']
        found_vars = [var for var in key_vars if var in df.columns]
        
        print(f"✅ Found {len(found_vars)}/4 key variables: {found_vars}")
        
        # Check state distribution
        if 'STABBR' in df.columns:
            states = df['STABBR'].value_counts()
            print(f"✅ {len(states)} states/territories represented")
        
    else:
        print("❌ HD2023 file not found")
    
    print()
    
    # Check SFAV2223
    print("3. SFAV2223 (Military Data)")
    print("-" * 30)
    
    sfav_path = raw_dir / "sfav2223.csv"
    if sfav_path.exists():
        df = pd.read_csv(sfav_path)
        print(f"✅ Loaded: {len(df)} institutions, {len(df.columns)} variables")
        
        if 'UNITID' in df.columns:
            print(f"✅ UNITID present for linking")
        
    else:
        print("❌ SFAV2223 file not found")
    
    print("\n" + "=" * 50)
    print("SUMMARY")
    print("=" * 50)
    
    # Final assessment
    have_drvic = drvic_path.exists()
    have_hd = hd_path.exists() 
    have_sfav = sfav_path.exists()
    
    if have_drvic and have_hd:
        print("🎉 SUCCESS: All critical datasets are ready!")
        print("\nYou can now proceed with:")
        print("1. Full validation: python scripts/validate_data.py")
        print("2. Data preparation: python scripts/prepare_data.py")
        print("3. Dashboard development with the analysis-ready datasets")
        
        if have_sfav:
            print("\n✅ Bonus: Military data available for specialized analysis")
            
    else:
        print("❌ MISSING critical datasets")
        if not have_drvic:
            print("   - DRVIC2023 (cost data) required")
        if not have_hd:
            print("   - HD2023 (institutional directory) required")

if __name__ == "__main__":
    main()