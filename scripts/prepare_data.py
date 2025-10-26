"""
IPEDS Data Preparation Pipeline
===============================

Comprehensive data cleaning, standardization, and integration workflow
for IPEDS datasets to create analysis-ready data for dashboard development.
"""

import pandas as pd
import numpy as np
from pathlib import Path
import json
from typing import Dict, List, Optional


class IPEDSDataPreparer:
    """Prepares IPEDS datasets for analysis and dashboard development."""
    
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
        
        # Variable mappings and metadata
        self.variable_labels = {
            # Tuition progression variables
            "TUFEYR0": "Tuition_2020_21",
            "TUFEYR1": "Tuition_2021_22", 
            "TUFEYR2": "Tuition_2022_23",
            "TUFEYR3": "Tuition_2023_24",
            
            # Cost of attendance variables (2023-24)
            "CINDON": "Cost_InDistrict_OnCampus",
            "CINSON": "Cost_InState_OnCampus",
            "COTSON": "Cost_OutOfState_OnCampus",
            "CINDOFF": "Cost_InDistrict_OffCampus",
            "CINSOFF": "Cost_InState_OffCampus",
            "COTSOFF": "Cost_OutOfState_OffCampus",
            "CINDFAM": "Cost_InDistrict_WithFamily",
            "CINSFAM": "Cost_InState_WithFamily", 
            "COTSFAM": "Cost_OutOfState_WithFamily",
            
            # Institution directory variables
            "INSTNM": "Institution_Name",
            "STABBR": "State_Code",
            "SECTOR": "Sector_Code"
        }
        
        # Cost scenario categories
        self.cost_scenarios = {
            "on_campus": ["CINDON", "CINSON", "COTSON"],
            "off_campus": ["CINDOFF", "CINSOFF", "COTSOFF"],
            "with_family": ["CINDFAM", "CINSFAM", "COTSFAM"]
        }
        
        # Residency categories
        self.residency_types = {
            "in_district": ["CINDON", "CINDOFF", "CINDFAM"],
            "in_state": ["CINSON", "CINSOFF", "CINSFAM"],
            "out_of_state": ["COTSON", "COTSOFF", "COTSFAM"]
        }

    def load_raw_dataset(self, dataset_name: str) -> Optional[pd.DataFrame]:
        """Load a raw dataset from the data directory."""
        try:
            dataset_dir = self.raw_data_dir / dataset_name
            
            # Find the Excel data file (not dictionary)
            excel_files = list(dataset_dir.glob("*.xlsx"))
            data_files = [f for f in excel_files 
                         if "dict" not in f.name.lower()]
            
            if not data_files:
                print(f"No Excel data file found for {dataset_name}")
                return None
            
            data_file = data_files[0]
            print(f"Loading {dataset_name} from: {data_file.name}")
            
            df = pd.read_excel(data_file)
            print(f"Loaded {len(df)} rows, {len(df.columns)} columns")
            
            return df
            
        except Exception as e:
            print(f"Error loading {dataset_name}: {e}")
            return None

    def clean_drvic_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Clean and standardize DRVIC2023 cost data."""
        print("Cleaning DRVIC2023 data...")
        
        # Create a copy to avoid modifying original
        cleaned_df = df.copy()
        
        # Ensure UNITID is integer
        cleaned_df['UNITID'] = pd.to_numeric(cleaned_df['UNITID'], errors='coerce')
        
        # Define cost and tuition columns
        cost_columns = [
            "CINDON", "CINSON", "COTSON", "CINDOFF", "CINSOFF", 
            "COTSOFF", "CINDFAM", "CINSFAM", "COTSFAM"
        ]
        tuition_columns = ["TUFEYR0", "TUFEYR1", "TUFEYR2", "TUFEYR3"]
        
        # Clean cost and tuition variables
        all_money_vars = cost_columns + tuition_columns
        
        for col in all_money_vars:
            if col in cleaned_df.columns:
                # Convert to numeric, handling IPEDS missing value codes
                cleaned_df[col] = pd.to_numeric(cleaned_df[col], errors='coerce')
                
                # Remove negative values (likely missing data codes)
                cleaned_df.loc[cleaned_df[col] < 0, col] = np.nan
                
                # Remove unreasonably high values (likely data errors)
                upper_bound = 150000  # $150K seems like reasonable upper bound
                cleaned_df.loc[cleaned_df[col] > upper_bound, col] = np.nan
        
        # Create calculated fields
        
        # Tuition inflation rates
        if all(col in cleaned_df.columns for col in tuition_columns):
            # Calculate year-over-year growth rates
            cleaned_df['Tuition_Growth_2021'] = self.calculate_growth_rate(
                cleaned_df['TUFEYR1'], cleaned_df['TUFEYR0']
            )
            cleaned_df['Tuition_Growth_2022'] = self.calculate_growth_rate(
                cleaned_df['TUFEYR2'], cleaned_df['TUFEYR1'] 
            )
            cleaned_df['Tuition_Growth_2023'] = self.calculate_growth_rate(
                cleaned_df['TUFEYR3'], cleaned_df['TUFEYR2']
            )
            
            # Calculate total growth over 4 years
            cleaned_df['Tuition_Growth_Total'] = self.calculate_growth_rate(
                cleaned_df['TUFEYR3'], cleaned_df['TUFEYR0']
            )
        
        # Cost differentials (premiums for different scenarios)
        cost_diffs = []
        
        # Out-of-state premium over in-state
        for living_situation in ['OnCampus', 'OffCampus', 'WithFamily']:
            in_state_col = f"CINS{living_situation[:2].upper()}"
            out_state_col = f"COTS{living_situation[:2].upper()}" 
            
            if living_situation == 'OnCampus':
                in_state_col = "CINSON"
                out_state_col = "COTSON"
            elif living_situation == 'OffCampus':
                in_state_col = "CINSOFF"
                out_state_col = "COTSOFF"
            elif living_situation == 'WithFamily':
                in_state_col = "CINSFAM"
                out_state_col = "COTSFAM"
            
            if in_state_col in cleaned_df.columns and out_state_col in cleaned_df.columns:
                premium_col = f"OutOfState_Premium_{living_situation}"
                cleaned_df[premium_col] = (
                    cleaned_df[out_state_col] - cleaned_df[in_state_col]
                )
                cost_diffs.append(premium_col)
        
        # Living situation cost differences (on-campus vs off-campus vs family)
        for residency in ['InState', 'OutOfState']:
            res_code = "CINS" if residency == 'InState' else "COTS"
            
            on_campus_col = f"{res_code}ON"
            off_campus_col = f"{res_code}OFF" 
            family_col = f"{res_code}FAM"
            
            if all(col in cleaned_df.columns for col in [on_campus_col, off_campus_col]):
                diff_col = f"{residency}_OnCampus_vs_OffCampus"
                cleaned_df[diff_col] = (
                    cleaned_df[on_campus_col] - cleaned_df[off_campus_col]
                )
                cost_diffs.append(diff_col)
            
            if all(col in cleaned_df.columns for col in [off_campus_col, family_col]):
                diff_col = f"{residency}_OffCampus_vs_Family"
                cleaned_df[diff_col] = (
                    cleaned_df[off_campus_col] - cleaned_df[family_col]
                )
                cost_diffs.append(diff_col)
        
        # Add metadata about the cleaning process
        cleaned_df.attrs['cleaning_info'] = {
            'original_rows': len(df),
            'final_rows': len(cleaned_df),
            'calculated_fields_added': len(cost_diffs) + 4,  # 4 tuition growth fields
            'cleaning_timestamp': pd.Timestamp.now().isoformat()
        }
        
        print(f"DRVIC2023 cleaning complete: {len(cleaned_df)} rows")
        print(f"Added {len(cost_diffs) + 4} calculated fields")
        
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
        # This is a simplified mapping - actual IPEDS codes are more complex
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
        # Only calculate where both values exist and previous is positive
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
        
        # Merge on UNITID (inner join to keep only matching institutions)
        integrated_df = pd.merge(
            drvic_df, 
            hd_df[['UNITID', 'INSTNM', 'STABBR', 'Region', 'SECTOR', 'Institution_Type']],
            on='UNITID',
            how='inner'
        )
        
        print(f"Integration complete: {len(integrated_df)} institutions matched")
        print(f"Lost {len(drvic_df) - len(integrated_df)} institutions in merge")
        
        return integrated_df

    def create_cost_scenario_table(self, df: pd.DataFrame) -> pd.DataFrame:
        """Create a reshaped table for cost scenario analysis."""
        print("Creating cost scenario analysis table...")
        
        # Define the cost variables and their metadata
        cost_vars = {
            "CINDON": {"residency": "In-District", "living": "On-Campus"},
            "CINSON": {"residency": "In-State", "living": "On-Campus"},
            "COTSON": {"residency": "Out-of-State", "living": "On-Campus"},
            "CINDOFF": {"residency": "In-District", "living": "Off-Campus"},
            "CINSOFF": {"residency": "In-State", "living": "Off-Campus"},
            "COTSOFF": {"residency": "Out-of-State", "living": "Off-Campus"},
            "CINDFAM": {"residency": "In-District", "living": "With-Family"},
            "CINSFAM": {"residency": "In-State", "living": "With-Family"},
            "COTSFAM": {"residency": "Out-of-State", "living": "With-Family"}
        }
        
        # Prepare base columns for the scenario table
        base_cols = ['UNITID', 'INSTNM', 'STABBR', 'Region', 'Institution_Type']
        
        scenario_records = []
        
        for unitid in df['UNITID'].dropna():
            inst_row = df[df['UNITID'] == unitid].iloc[0]
            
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
        
        base_cols = ['UNITID', 'INSTNM', 'STABBR', 'Region', 'Institution_Type']
        
        trend_records = []
        
        for unitid in df['UNITID'].dropna():
            inst_row = df[df['UNITID'] == unitid].iloc[0]
            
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
                    
                    # Add growth rate if not the first year
                    if i > 0:
                        growth_col = f'Tuition_Growth_{years[i][:4]}'
                        if growth_col in inst_row and pd.notna(inst_row[growth_col]):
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
                "preparation_pipeline": "IPEDSDataPreparer",
                "datasets_included": list(datasets.keys())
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
                
                # Add descriptive statistics for numeric columns
                if df[col].dtype in ['int64', 'float64']:
                    clean_col = df[col].dropna()
                    if len(clean_col) > 0:
                        col_info.update({
                            "min_value": float(clean_col.min()),
                            "max_value": float(clean_col.max()),
                            "mean_value": round(float(clean_col.mean()), 2),
                            "median_value": float(clean_col.median())
                        })
                
                # Add label if available
                if col in self.variable_labels:
                    col_info["label"] = self.variable_labels[col]
                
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
            "cost_scenarios": "Reshaped data for cost scenario analysis (9 cost scenarios per institution)",
            "tuition_trends": "Historical tuition data (2020-2024) for trend analysis",
            "institution_directory": "Cleaned institutional directory information"
        }
        
        return descriptions.get(dataset_name, "Processed IPEDS dataset")

    def prepare_all_datasets(self) -> Dict[str, pd.DataFrame]:
        """Run the complete data preparation pipeline."""
        print("IPEDS Data Preparation Pipeline")
        print("=" * 50)
        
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
        
        # Create summary report
        self.create_preparation_summary(final_datasets)
        
        print("\n🎉 Data preparation complete!")
        print(f"Analysis-ready datasets saved to: {self.outputs_dir}")
        
        return final_datasets

    def create_preparation_summary(self, datasets: Dict[str, pd.DataFrame]):
        """Create a summary of the preparation process."""
        summary_lines = [
            "IPEDS Data Preparation Summary",
            "=" * 40,
            f"Preparation Date: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "",
            "Datasets Created:",
        ]
        
        for name, df in datasets.items():
            summary_lines.append(f"  {name}: {len(df)} rows, {len(df.columns)} columns")
        
        summary_lines.extend([
            "",
            "Key Features Added:",
            "  - Tuition growth rates (2020-2024)",
            "  - Cost differentials by residency/living situation",
            "  - Geographic regions (Census divisions)",
            "  - Institution type categories",
            "  - Cost scenario analysis format",
            "  - Historical trend analysis format",
            "",
            "Output Files:",
            "  - Excel (.xlsx) and CSV (.csv) for each dataset",
            "  - Comprehensive data dictionary (JSON)",
            "  - Preparation summary and documentation",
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
        
        print("\nNext Steps:")
        print("1. Review the data dictionary and preparation summary")
        print("2. Load analysis-ready datasets into dashboard development tool")
        print("3. Begin exploratory data analysis and visualization development")
        
    except Exception as e:
        print(f"Error in data preparation: {e}")
        raise


if __name__ == "__main__":
    main()