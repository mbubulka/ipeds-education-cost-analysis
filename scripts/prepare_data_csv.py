"""
IPEDS Data Preparation Pipeline - CSV Version
=============================================

Updated to work with CSV files instead of Excel files.
"""

import pandas as pd
import numpy as np
from pathlib import Path
import json
from typing import Dict, Optional


class IPEDSDataPreparer:
    """Prepares IPEDS CSV datasets for analysis and dashboard development."""
    
    def __init__(self, base_dir=None):
        if base_dir is None:
            base_dir = Path(__file__).parent.parent
        else:
            base_dir = Path(base_dir)
            
        self.base_dir = base_dir
        self.raw_data_dir = self.base_dir / "data" / "raw"
        self.processed_dir = self.base_dir / "data" / "processed"
        self.outputs_dir = self.base_dir / "outputs" / "analysis_ready"
        
        # Create directories
        self.processed_dir.mkdir(parents=True, exist_ok=True)
        self.outputs_dir.mkdir(parents=True, exist_ok=True)
        
        print(f"Raw data directory: {self.raw_data_dir}")
        print(f"Output directory: {self.outputs_dir}")

    def load_raw_dataset(self, dataset_name: str) -> Optional[pd.DataFrame]:
        """Load a raw CSV dataset."""
        try:
            if dataset_name == "DRVIC2023":
                # Look for DRVIC2023 CSV file
                csv_path = self.raw_data_dir / "DRVIC2023" / "drvic2023.csv"
                if not csv_path.exists():
                    print(f"DRVIC2023 CSV not found at: {csv_path}")
                    return None
                    
            elif dataset_name == "HD2023":
                # Look for HD2023 CSV file  
                csv_path = self.raw_data_dir / "HD2023" / "HD2023.csv"
                if not csv_path.exists():
                    print(f"HD2023 CSV not found at: {csv_path}")
                    return None
                    
            elif dataset_name == "SFAV2223":
                # Look for SFAV2223 CSV file
                csv_path = self.raw_data_dir / "sfav2223.csv"
                if not csv_path.exists():
                    print(f"SFAV2223 CSV not found at: {csv_path}")
                    return None
            else:
                print(f"Unknown dataset: {dataset_name}")
                return None
            
            print(f"Loading {dataset_name} from: {csv_path}")
            df = pd.read_csv(csv_path)
            print(f"Loaded {len(df)} rows, {len(df.columns)} columns")
            
            return df
            
        except Exception as e:
            print(f"Error loading {dataset_name}: {e}")
            return None

    def clean_drvic_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Clean and standardize DRVIC2023 cost data."""
        print("Cleaning DRVIC2023 data...")
        
        cleaned_df = df.copy()
        
        # Ensure UNITID is integer
        cleaned_df['UNITID'] = pd.to_numeric(cleaned_df['UNITID'], errors='coerce')
        
        # Available cost columns (based on our validation)
        cost_columns = [
            "CINDON", "CINSON", "COTSON", "CINDOFF", "CINSOFF", 
            "COTSOFF", "CINDFAM", "CINSFAM"  # COTSFAM is missing
        ]
        tuition_columns = ["TUFEYR0", "TUFEYR1", "TUFEYR2", "TUFEYR3"]
        
        # Clean cost and tuition variables
        all_money_vars = cost_columns + tuition_columns
        
        for col in all_money_vars:
            if col in cleaned_df.columns:
                # Convert to numeric, handling missing values
                cleaned_df[col] = pd.to_numeric(cleaned_df[col], errors='coerce')
                
                # Remove negative values (likely missing data codes)
                cleaned_df.loc[cleaned_df[col] < 0, col] = np.nan
                
                # Remove unreasonably high values (>$150K)
                upper_bound = 150000
                cleaned_df.loc[cleaned_df[col] > upper_bound, col] = np.nan
        
        # Calculate tuition growth rates
        if all(col in cleaned_df.columns for col in tuition_columns):
            cleaned_df['Tuition_Growth_2021'] = self.calculate_growth_rate(
                cleaned_df['TUFEYR1'], cleaned_df['TUFEYR0']
            )
            cleaned_df['Tuition_Growth_2022'] = self.calculate_growth_rate(
                cleaned_df['TUFEYR2'], cleaned_df['TUFEYR1'] 
            )
            cleaned_df['Tuition_Growth_2023'] = self.calculate_growth_rate(
                cleaned_df['TUFEYR3'], cleaned_df['TUFEYR2']
            )
            cleaned_df['Tuition_Growth_Total'] = self.calculate_growth_rate(
                cleaned_df['TUFEYR3'], cleaned_df['TUFEYR0']
            )
        
        # Calculate cost differentials
        # Out-of-state premiums
        if 'CINSON' in cleaned_df.columns and 'COTSON' in cleaned_df.columns:
            cleaned_df['OutOfState_Premium_OnCampus'] = (
                cleaned_df['COTSON'] - cleaned_df['CINSON']
            )
        
        if 'CINSOFF' in cleaned_df.columns and 'COTSOFF' in cleaned_df.columns:
            cleaned_df['OutOfState_Premium_OffCampus'] = (
                cleaned_df['COTSOFF'] - cleaned_df['CINSOFF']
            )
        
        if 'CINSFAM' in cleaned_df.columns and 'COTSFAM' in cleaned_df.columns:
            cleaned_df['OutOfState_Premium_WithFamily'] = (
                cleaned_df['COTSFAM'] - cleaned_df['CINSFAM']
            )
        
        # Living situation differentials
        if 'CINSON' in cleaned_df.columns and 'CINSOFF' in cleaned_df.columns:
            cleaned_df['InState_OnCampus_vs_OffCampus'] = (
                cleaned_df['CINSON'] - cleaned_df['CINSOFF']
            )
        
        if 'CINSOFF' in cleaned_df.columns and 'CINSFAM' in cleaned_df.columns:
            cleaned_df['InState_OffCampus_vs_Family'] = (
                cleaned_df['CINSOFF'] - cleaned_df['CINSFAM']
            )
        
        print(f"DRVIC2023 cleaning complete: {len(cleaned_df)} rows")
        return cleaned_df

    def clean_hd_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Clean and standardize HD2023 institutional directory data."""
        print("Cleaning HD2023 data...")
        
        cleaned_df = df.copy()
        
        # Ensure UNITID is integer
        cleaned_df['UNITID'] = pd.to_numeric(cleaned_df['UNITID'], errors='coerce')
        
        # Clean institution name
        if 'INSTNM' in cleaned_df.columns:
            cleaned_df['INSTNM'] = cleaned_df['INSTNM'].astype(str).str.strip()
        
        # Standardize state abbreviations
        if 'STABBR' in cleaned_df.columns:
            cleaned_df['STABBR'] = cleaned_df['STABBR'].astype(str).str.strip().str.upper()
        
        # Create geographic regions
        if 'STABBR' in cleaned_df.columns:
            cleaned_df['Region'] = cleaned_df['STABBR'].map(self.get_census_region)
        
        # Create institutional type categories
        if 'SECTOR' in cleaned_df.columns:
            cleaned_df['Institution_Type'] = cleaned_df['SECTOR'].map(
                self.get_institution_type
            )
        
        print(f"HD2023 cleaning complete: {len(cleaned_df)} rows")
        return cleaned_df

    def get_census_region(self, state_abbr: str) -> str:
        """Map state abbreviations to census regions."""
        region_mapping = {
            # Northeast
            'CT': 'Northeast', 'ME': 'Northeast', 'MA': 'Northeast', 'NH': 'Northeast',
            'RI': 'Northeast', 'VT': 'Northeast', 'NJ': 'Northeast', 'NY': 'Northeast', 
            'PA': 'Northeast',
            
            # Midwest  
            'IL': 'Midwest', 'IN': 'Midwest', 'MI': 'Midwest', 'OH': 'Midwest',
            'WI': 'Midwest', 'IA': 'Midwest', 'KS': 'Midwest', 'MN': 'Midwest',
            'MO': 'Midwest', 'NE': 'Midwest', 'ND': 'Midwest', 'SD': 'Midwest',
            
            # South
            'DE': 'South', 'FL': 'South', 'GA': 'South', 'MD': 'South', 'NC': 'South',
            'SC': 'South', 'VA': 'South', 'DC': 'South', 'WV': 'South', 'AL': 'South',
            'KY': 'South', 'MS': 'South', 'TN': 'South', 'AR': 'South', 'LA': 'South',
            'OK': 'South', 'TX': 'South',
            
            # West
            'AZ': 'West', 'CO': 'West', 'ID': 'West', 'MT': 'West', 'NV': 'West',
            'NM': 'West', 'UT': 'West', 'WY': 'West', 'AK': 'West', 'CA': 'West',
            'HI': 'West', 'OR': 'West', 'WA': 'West'
        }
        
        return region_mapping.get(state_abbr, 'Other')

    def get_institution_type(self, sector_code) -> str:
        """Map IPEDS sector codes to simplified institution types."""
        if pd.isna(sector_code):
            return 'Unknown'
        
        try:
            sector = int(sector_code)
            
            if sector in [1, 2]:
                return 'Public 4-year'
            elif sector in [3]:
                return 'Private 4-year'
            elif sector in [4, 5]:
                return 'Public 2-year'
            elif sector in [6, 7]:
                return 'Private 2-year'
            else:
                return 'Other'
                
        except (ValueError, TypeError):
            return 'Unknown'

    def calculate_growth_rate(self, current_value: pd.Series, 
                            previous_value: pd.Series) -> pd.Series:
        """Calculate percentage growth rate between two values."""
        mask = (current_value.notna() & previous_value.notna() & 
                (previous_value > 0))
        
        growth_rate = pd.Series(index=current_value.index, dtype=float)
        growth_rate[mask] = (
            (current_value[mask] - previous_value[mask]) / previous_value[mask] * 100
        )
        
        return growth_rate

    def integrate_datasets(self, drvic_df: pd.DataFrame, 
                          hd_df: pd.DataFrame) -> pd.DataFrame:
        """Integrate DRVIC and HD datasets on UNITID."""
        print("Integrating datasets...")
        
        # Select key columns from HD dataset
        hd_cols = ['UNITID', 'INSTNM', 'STABBR', 'Region', 'SECTOR', 'Institution_Type']
        hd_subset = hd_df[hd_cols].copy()
        
        # Merge datasets
        integrated_df = pd.merge(
            drvic_df, 
            hd_subset,
            on='UNITID',
            how='inner'
        )
        
        print(f"Integration complete: {len(integrated_df)} institutions matched")
        print(f"Lost {len(drvic_df) - len(integrated_df)} institutions in merge")
        
        return integrated_df

    def create_cost_scenario_table(self, df: pd.DataFrame) -> pd.DataFrame:
        """Create a reshaped table for cost scenario analysis."""
        print("Creating cost scenario analysis table...")
        
        # Available cost variables (COTSFAM is missing)
        cost_vars = {
            "CINDON": {"residency": "In-District", "living": "On-Campus"},
            "CINSON": {"residency": "In-State", "living": "On-Campus"},
            "COTSON": {"residency": "Out-of-State", "living": "On-Campus"},
            "CINDOFF": {"residency": "In-District", "living": "Off-Campus"},
            "CINSOFF": {"residency": "In-State", "living": "Off-Campus"},
            "COTSOFF": {"residency": "Out-of-State", "living": "Off-Campus"},
            "CINDFAM": {"residency": "In-District", "living": "With-Family"},
            "CINSFAM": {"residency": "In-State", "living": "With-Family"}
        }
        
        scenario_records = []
        
        for _, inst_row in df.iterrows():
            unitid = inst_row['UNITID']
            
            for cost_var, metadata in cost_vars.items():
                if cost_var in df.columns and pd.notna(inst_row[cost_var]):
                    record = {
                        'UNITID': unitid,
                        'Institution_Name': inst_row.get('INSTNM', ''),
                        'State_Code': inst_row.get('STABBR', ''),
                        'Region': inst_row.get('Region', ''),
                        'Institution_Type': inst_row.get('Institution_Type', ''),
                        'Residency_Status': metadata['residency'],
                        'Living_Situation': metadata['living'],
                        'Cost_Scenario': f"{metadata['residency']}_{metadata['living']}",
                        'Total_Cost': inst_row[cost_var],
                        'Academic_Year': '2023-24'
                    }
                    scenario_records.append(record)
        
        scenario_df = pd.DataFrame(scenario_records)
        print(f"Created scenario table: {len(scenario_df)} cost scenarios")
        
        return scenario_df

    def create_tuition_trend_table(self, df: pd.DataFrame) -> pd.DataFrame:
        """Create a table focused on tuition trends over time."""
        print("Creating tuition trend analysis table...")
        
        tuition_vars = ['TUFEYR0', 'TUFEYR1', 'TUFEYR2', 'TUFEYR3']
        years = ['2020-21', '2021-22', '2022-23', '2023-24']
        
        trend_records = []
        
        for _, inst_row in df.iterrows():
            unitid = inst_row['UNITID']
            
            for i, (tuition_var, year) in enumerate(zip(tuition_vars, years)):
                if tuition_var in df.columns and pd.notna(inst_row[tuition_var]):
                    record = {
                        'UNITID': unitid,
                        'Institution_Name': inst_row.get('INSTNM', ''),
                        'State_Code': inst_row.get('STABBR', ''),
                        'Region': inst_row.get('Region', ''),
                        'Institution_Type': inst_row.get('Institution_Type', ''),
                        'Academic_Year': year,
                        'Year_Numeric': 2020 + i,
                        'Tuition_and_Fees': inst_row[tuition_var]
                    }
                    
                    # Add growth rate if available
                    if i > 0:
                        growth_col = f'Tuition_Growth_{years[i][:4]}'
                        if growth_col in df.columns and pd.notna(inst_row[growth_col]):
                            record['Growth_Rate_Percent'] = inst_row[growth_col]
                    
                    trend_records.append(record)
        
        trend_df = pd.DataFrame(trend_records)
        print(f"Created trend table: {len(trend_df)} tuition data points")
        
        return trend_df

    def save_processed_datasets(self, datasets: Dict[str, pd.DataFrame]):
        """Save all processed datasets to Excel and CSV formats."""
        print("\nSaving processed datasets...")
        
        for name, df in datasets.items():
            # Save as Excel
            excel_path = self.outputs_dir / f"{name}.xlsx"
            df.to_excel(excel_path, index=False)
            
            # Save as CSV
            csv_path = self.outputs_dir / f"{name}.csv"
            df.to_csv(csv_path, index=False)
            
            print(f"Saved {name}: {len(df)} rows")
            print(f"  Excel: {excel_path}")
            print(f"  CSV: {csv_path}")

    def create_data_dictionary(self, datasets: Dict[str, pd.DataFrame]):
        """Create a comprehensive data dictionary."""
        print("Creating data dictionary...")
        
        data_dict = {
            "metadata": {
                "creation_date": pd.Timestamp.now().isoformat(),
                "source": "IPEDS DRVIC2023, HD2023, SFAV2223",
                "preparation_pipeline": "IPEDSDataPreparer_CSV",
                "datasets_included": list(datasets.keys()),
                "note": "COTSFAM variable was not available in source data"
            },
            "datasets": {}
        }
        
        for dataset_name, df in datasets.items():
            dataset_info = {
                "description": self.get_dataset_description(dataset_name),
                "row_count": len(df),
                "column_count": len(df.columns),
                "variables": {}
            }
            
            # Document each variable
            for col in df.columns:
                col_info = {
                    "data_type": str(df[col].dtype),
                    "non_null_count": int(df[col].count()),
                    "missing_count": int(df[col].isna().sum()),
                    "missing_percentage": round(df[col].isna().sum() / len(df) * 100, 1)
                }
                
                # Add statistics for numeric columns
                if df[col].dtype in ['int64', 'float64']:
                    clean_col = df[col].dropna()
                    if len(clean_col) > 0:
                        col_info.update({
                            "min_value": float(clean_col.min()),
                            "max_value": float(clean_col.max()),
                            "mean_value": round(float(clean_col.mean()), 2),
                            "median_value": float(clean_col.median())
                        })
                
                dataset_info["variables"][col] = col_info
            
            data_dict["datasets"][dataset_name] = dataset_info
        
        # Save data dictionary
        dict_path = self.outputs_dir / "data_dictionary.json"
        with open(dict_path, 'w') as f:
            json.dump(data_dict, f, indent=2)
        
        print(f"Data dictionary saved: {dict_path}")
        return data_dict

    def get_dataset_description(self, dataset_name: str) -> str:
        """Get description for a dataset."""
        descriptions = {
            "integrated_cost_data": "Comprehensive cost and institutional data with calculated fields",
            "cost_scenarios": "Reshaped data for cost scenario analysis (8 available scenarios per institution)",
            "tuition_trends": "Historical tuition data (2020-2024) for trend analysis",
            "institution_directory": "Cleaned institutional directory information"
        }
        
        return descriptions.get(dataset_name, "Processed IPEDS dataset")

    def prepare_all_datasets(self) -> Dict[str, pd.DataFrame]:
        """Run the complete data preparation pipeline."""
        print("IPEDS Data Preparation Pipeline (CSV Version)")
        print("=" * 60)
        
        # Load raw datasets
        print("\n1. Loading raw datasets...")
        drvic_raw = self.load_raw_dataset("DRVIC2023")
        hd_raw = self.load_raw_dataset("HD2023")
        
        if drvic_raw is None:
            raise ValueError("Could not load DRVIC2023 dataset")
        if hd_raw is None:
            raise ValueError("Could not load HD2023 dataset")
        
        # Clean individual datasets
        print("\n2. Cleaning datasets...")
        drvic_clean = self.clean_drvic_data(drvic_raw)
        hd_clean = self.clean_hd_data(hd_raw)
        
        # Integrate datasets
        print("\n3. Integrating datasets...")
        integrated_data = self.integrate_datasets(drvic_clean, hd_clean)
        
        # Create analysis-ready tables
        print("\n4. Creating analysis tables...")
        cost_scenarios = self.create_cost_scenario_table(integrated_data)
        tuition_trends = self.create_tuition_trend_table(integrated_data)
        
        # Compile final datasets
        final_datasets = {
            "integrated_cost_data": integrated_data,
            "cost_scenarios": cost_scenarios,
            "tuition_trends": tuition_trends,
            "institution_directory": hd_clean
        }
        
        # Save datasets
        print("\n5. Saving processed datasets...")
        self.save_processed_datasets(final_datasets)
        
        # Create data dictionary
        print("\n6. Creating documentation...")
        self.create_data_dictionary(final_datasets)
        
        # Create summary
        self.create_preparation_summary(final_datasets)
        
        print("\n🎉 Data preparation complete!")
        print(f"Analysis-ready datasets saved to: {self.outputs_dir}")
        
        return final_datasets

    def create_preparation_summary(self, datasets: Dict[str, pd.DataFrame]):
        """Create a summary of the preparation process."""
        summary_lines = [
            "IPEDS Data Preparation Summary (CSV Version)",
            "=" * 50,
            f"Preparation Date: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "",
            "Source Files:",
            "  - DRVIC2023/drvic2023.csv (cost data)",
            "  - HD2023/HD2023.csv (institutional directory)",
            "  - sfav2223.csv (military data - available but not integrated)",
            "",
            "Datasets Created:",
        ]
        
        for name, df in datasets.items():
            summary_lines.append(f"  {name}: {len(df)} rows, {len(df.columns)} columns")
        
        summary_lines.extend([
            "",
            "Key Features:",
            "  - 8 of 9 cost scenarios (COTSFAM not available)",
            "  - Tuition growth rates (2020-2024)", 
            "  - Cost differentials by residency/living situation",
            "  - Geographic regions and institution types",
            "  - Multiple output formats (Excel + CSV)",
            "",
            "Ready for Dashboard Development!"
        ])
        
        summary_text = "\n".join(summary_lines)
        
        summary_path = self.outputs_dir / "preparation_summary.txt"
        with open(summary_path, 'w') as f:
            f.write(summary_text)
        
        print(f"Preparation summary saved: {summary_path}")


def main():
    """Run the complete data preparation pipeline."""
    preparer = IPEDSDataPreparer()
    
    try:
        final_datasets = preparer.prepare_all_datasets()
        
        print(f"\nSuccess! Created {len(final_datasets)} analysis-ready datasets")
        print("\nNext Steps:")
        print("1. Review files in outputs/analysis_ready/")
        print("2. Import data into your dashboard tool (Power BI, Tableau, etc.)")
        print("3. Begin building visualizations!")
        
    except Exception as e:
        print(f"Error in data preparation: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()