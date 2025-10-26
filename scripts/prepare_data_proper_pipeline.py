"""
IPEDS Data Preparation Pipeline - Proper Two-Stage Architecture
=============================================================

Implements proper data pipeline:
Stage 1: Raw Data → Processed Data (Cleaning & Standardization)
Stage 2: Processed Data → Analysis Ready (Dashboard Optimization)

This ensures better data governance, traceability, and reusability.
"""

import pandas as pd
import numpy as np
from pathlib import Path
import json
from typing import Dict, Optional, Tuple
from datetime import datetime
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('pipeline.log'),
        logging.StreamHandler()
    ]
)

class IPEDSDataPipeline:
    """Two-stage IPEDS data preparation pipeline with proper architecture."""
    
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
        
        # Pipeline state tracking
        self.pipeline_state = {
            "stage1_completed": False,
            "stage2_completed": False,
            "last_run": None,
            "processed_files": [],
            "output_files": []
        }
        
        logging.info(f"Pipeline initialized:")
        logging.info(f"  Raw data: {self.raw_data_dir}")
        logging.info(f"  Processed: {self.processed_dir}")
        logging.info(f"  Outputs: {self.outputs_dir}")

    # ==========================================================================
    # STAGE 1: RAW DATA → PROCESSED DATA (CLEANING & STANDARDIZATION)
    # ==========================================================================

    def run_stage1_data_cleaning(self) -> bool:
        """
        Stage 1: Load raw data, clean, standardize, and save to processed/.
        
        Returns:
            bool: True if stage completed successfully
        """
        logging.info("="*60)
        logging.info("STAGE 1: DATA CLEANING & STANDARDIZATION")
        logging.info("="*60)
        
        try:
            # Load raw datasets
            logging.info("Loading raw datasets...")
            drvic_raw = self.load_raw_dataset("DRVIC2023")
            hd_raw = self.load_raw_dataset("HD2023")
            
            if drvic_raw is None or hd_raw is None:
                logging.error("Failed to load required raw datasets")
                return False
            
            # Clean individual datasets
            logging.info("Cleaning DRVIC2023 dataset...")
            drvic_cleaned = self.clean_drvic_data(drvic_raw)
            
            logging.info("Cleaning HD2023 dataset...")
            hd_cleaned = self.clean_hd_data(hd_raw)
            
            # Save cleaned datasets to processed/
            cleaned_datasets = {
                "drvic2023_cleaned": drvic_cleaned,
                "hd2023_cleaned": hd_cleaned
            }
            
            self.save_cleaned_datasets(cleaned_datasets)
            
            # Create and save processing metadata
            self.save_stage1_metadata(drvic_raw, hd_raw, drvic_cleaned, hd_cleaned)
            
            self.pipeline_state["stage1_completed"] = True
            self.pipeline_state["processed_files"] = list(cleaned_datasets.keys())
            
            logging.info("STAGE 1 COMPLETED SUCCESSFULLY")
            return True
            
        except Exception as e:
            logging.error(f"STAGE 1 FAILED: {str(e)}")
            return False

    def load_raw_dataset(self, dataset_name: str) -> Optional[pd.DataFrame]:
        """Load a raw CSV dataset with error handling."""
        try:
            if dataset_name == "DRVIC2023":
                csv_path = self.raw_data_dir / "DRVIC2023" / "drvic2023.csv"
            elif dataset_name == "HD2023":
                csv_path = self.raw_data_dir / "HD2023" / "HD2023.csv"
            else:
                logging.error(f"Unknown dataset: {dataset_name}")
                return None
                
            if not csv_path.exists():
                logging.error(f"File not found: {csv_path}")
                return None
                
            df = pd.read_csv(csv_path)
            logging.info(f"Loaded {dataset_name}: {len(df):,} rows, {len(df.columns)} columns")
            return df
            
        except Exception as e:
            logging.error(f"Error loading {dataset_name}: {str(e)}")
            return None

    def clean_drvic_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Clean and standardize DRVIC2023 cost data."""
        logging.info("Applying DRVIC2023 data cleaning rules...")
        
        cleaned_df = df.copy()
        
        # Ensure UNITID is integer
        cleaned_df['UNITID'] = pd.to_numeric(cleaned_df['UNITID'], errors='coerce')
        
        # Remove rows with missing UNITID
        initial_rows = len(cleaned_df)
        cleaned_df = cleaned_df.dropna(subset=['UNITID'])
        removed_rows = initial_rows - len(cleaned_df)
        if removed_rows > 0:
            logging.info(f"Removed {removed_rows} rows with missing UNITID")
        
        # Clean cost variables
        cost_columns = [
            'CINDON', 'CINSON', 'COTSON',  # On-campus costs
            'CINDOFF', 'CINSOFF', 'COTSOFF',  # Off-campus costs  
            'CINDFAM', 'CINSFAM'  # Living with family costs (COTSFAM not available)
        ]
        
        # Clean tuition variables
        tuition_columns = ['TUFEYR0', 'TUFEYR1', 'TUFEYR2', 'TUFEYR3']
        
        # Apply cleaning to cost columns
        for col in cost_columns + tuition_columns:
            if col in cleaned_df.columns:
                # Convert to numeric
                cleaned_df[col] = pd.to_numeric(cleaned_df[col], errors='coerce')
                
                # Remove negative values (data errors)
                negative_count = (cleaned_df[col] < 0).sum()
                if negative_count > 0:
                    logging.info(f"Removed {negative_count} negative values from {col}")
                    cleaned_df.loc[cleaned_df[col] < 0, col] = np.nan
                
                # Remove unreasonably low values (<$500 for costs, <$100 for tuition)
                lower_bound = 100 if col.startswith('TUFE') else 500
                low_count = ((cleaned_df[col] > 0) & (cleaned_df[col] < lower_bound)).sum()
                if low_count > 0:
                    logging.info(f"Removed {low_count} unreasonably low values from {col}")
                    cleaned_df.loc[(cleaned_df[col] > 0) & (cleaned_df[col] < lower_bound), col] = np.nan
                
                # Remove unreasonably high values
                upper_bound = 150000
                high_count = (cleaned_df[col] > upper_bound).sum()
                if high_count > 0:
                    logging.info(f"Removed {high_count} unreasonably high values from {col}")
                    cleaned_df.loc[cleaned_df[col] > upper_bound, col] = np.nan
        
        # Calculate derived variables (growth rates and differentials)
        cleaned_df = self.calculate_derived_variables(cleaned_df, tuition_columns, cost_columns)
        
        logging.info(f"DRVIC2023 cleaning complete: {len(cleaned_df):,} rows retained")
        return cleaned_df

    def calculate_derived_variables(self, df: pd.DataFrame, tuition_cols: list, cost_cols: list) -> pd.DataFrame:
        """Calculate growth rates and cost differentials."""
        logging.info("Calculating derived variables...")
        
        # Calculate tuition growth rates
        if all(col in df.columns for col in tuition_cols):
            df['Tuition_Growth_2021'] = self.calculate_growth_rate(df['TUFEYR1'], df['TUFEYR0'])
            df['Tuition_Growth_2022'] = self.calculate_growth_rate(df['TUFEYR2'], df['TUFEYR1'])
            df['Tuition_Growth_2023'] = self.calculate_growth_rate(df['TUFEYR3'], df['TUFEYR2'])
            df['Tuition_Growth_Total_4Year'] = self.calculate_growth_rate(df['TUFEYR3'], df['TUFEYR0'])
            logging.info("Calculated tuition growth rates")
        
        # Calculate out-of-state premiums
        if 'CINSON' in df.columns and 'COTSON' in df.columns:
            df['OutOfState_Premium_OnCampus'] = df['COTSON'] - df['CINSON']
        if 'CINSOFF' in df.columns and 'COTSOFF' in df.columns:
            df['OutOfState_Premium_OffCampus'] = df['COTSOFF'] - df['CINSOFF']
        if 'CINSFAM' in df.columns:  # COTSFAM not available
            logging.info("Note: COTSFAM not available for family living out-of-state premium calculation")
            
        # Calculate living situation differentials
        if 'CINSON' in df.columns and 'CINSOFF' in df.columns:
            df['InState_OnCampus_vs_OffCampus'] = df['CINSON'] - df['CINSOFF']
        if 'CINSOFF' in df.columns and 'CINSFAM' in df.columns:
            df['InState_OffCampus_vs_Family'] = df['CINSOFF'] - df['CINSFAM']
            
        logging.info("Calculated cost differentials")
        return df

    def clean_hd_data(self, df: pd.DataFrame) -> pd.DataFrame:
        """Clean and standardize HD2023 institutional directory data."""
        logging.info("Applying HD2023 data cleaning rules...")
        
        cleaned_df = df.copy()
        
        # Ensure UNITID is integer
        cleaned_df['UNITID'] = pd.to_numeric(cleaned_df['UNITID'], errors='coerce')
        
        # Remove rows with missing UNITID
        initial_rows = len(cleaned_df)
        cleaned_df = cleaned_df.dropna(subset=['UNITID'])
        removed_rows = initial_rows - len(cleaned_df)
        if removed_rows > 0:
            logging.info(f"Removed {removed_rows} rows with missing UNITID")
        
        # Clean institution name
        if 'INSTNM' in cleaned_df.columns:
            cleaned_df['INSTNM'] = cleaned_df['INSTNM'].astype(str).str.strip()
            cleaned_df['INSTNM'] = cleaned_df['INSTNM'].replace('nan', np.nan)
        
        # Standardize state abbreviations
        if 'STABBR' in cleaned_df.columns:
            cleaned_df['STABBR'] = cleaned_df['STABBR'].astype(str).str.strip().str.upper()
            cleaned_df['STABBR'] = cleaned_df['STABBR'].replace('NAN', np.nan)
        
        # Create geographic regions
        if 'STABBR' in cleaned_df.columns:
            cleaned_df['Region'] = cleaned_df['STABBR'].map(self.get_census_region)
        
        # Create institutional type categories
        if 'SECTOR' in cleaned_df.columns:
            cleaned_df['Institution_Type'] = cleaned_df['SECTOR'].map(self.get_institution_type)
        
        # Clean control variable (Public/Private)
        if 'CONTROL' in cleaned_df.columns:
            control_mapping = {1: 'Public', 2: 'Private nonprofit', 3: 'Private for-profit'}
            cleaned_df['Control'] = cleaned_df['CONTROL'].map(control_mapping)
        
        logging.info(f"HD2023 cleaning complete: {len(cleaned_df):,} rows retained")
        return cleaned_df

    def get_census_region(self, state_abbr: str) -> str:
        """Map state abbreviations to census regions."""
        if pd.isna(state_abbr) or state_abbr == 'NAN':
            return 'Unknown'
            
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
        
        return region_mapping.get(str(state_abbr).upper(), 'Other')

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

    def calculate_growth_rate(self, current_value: pd.Series, previous_value: pd.Series) -> pd.Series:
        """Calculate percentage growth rate between two values."""
        mask = (current_value.notna() & previous_value.notna() & (previous_value > 0))
        
        growth_rate = pd.Series(index=current_value.index, dtype=float)
        growth_rate[mask] = ((current_value[mask] - previous_value[mask]) / previous_value[mask] * 100)
        
        return growth_rate

    def save_cleaned_datasets(self, datasets: Dict[str, pd.DataFrame]):
        """Save cleaned datasets to processed/ directory."""
        logging.info("Saving cleaned datasets to processed/ directory...")
        
        for name, df in datasets.items():
            # Save as CSV (primary format)
            csv_path = self.processed_dir / f"{name}.csv"
            df.to_csv(csv_path, index=False)
            
            # Save as Excel (backup format)
            excel_path = self.processed_dir / f"{name}.xlsx"
            df.to_excel(excel_path, index=False)
            
            logging.info(f"Saved {name}: {len(df):,} rows")
            logging.info(f"  CSV: {csv_path}")
            logging.info(f"  Excel: {excel_path}")

    def save_stage1_metadata(self, drvic_raw: pd.DataFrame, hd_raw: pd.DataFrame, 
                           drvic_cleaned: pd.DataFrame, hd_cleaned: pd.DataFrame):
        """Save metadata about Stage 1 processing."""
        metadata = {
            "stage": 1,
            "description": "Data Cleaning & Standardization",
            "timestamp": datetime.now().isoformat(),
            "processing_summary": {
                "drvic2023": {
                    "raw_rows": len(drvic_raw),
                    "cleaned_rows": len(drvic_cleaned),
                    "rows_removed": len(drvic_raw) - len(drvic_cleaned),
                    "raw_columns": len(drvic_raw.columns),
                    "cleaned_columns": len(drvic_cleaned.columns)
                },
                "hd2023": {
                    "raw_rows": len(hd_raw),
                    "cleaned_rows": len(hd_cleaned),
                    "rows_removed": len(hd_raw) - len(hd_cleaned),
                    "raw_columns": len(hd_raw.columns),
                    "cleaned_columns": len(hd_cleaned.columns)
                }
            },
            "data_quality_checks": {
                "negative_costs_removed": True,
                "unrealistic_values_filtered": True,
                "missing_unitids_removed": True,
                "derived_variables_calculated": True
            }
        }
        
        metadata_path = self.processed_dir / "stage1_metadata.json"
        with open(metadata_path, 'w') as f:
            json.dump(metadata, f, indent=2)
            
        logging.info(f"Stage 1 metadata saved: {metadata_path}")

    # ==========================================================================
    # STAGE 2: PROCESSED DATA → ANALYSIS READY (DASHBOARD OPTIMIZATION)
    # ==========================================================================

    def run_stage2_dashboard_preparation(self) -> bool:
        """
        Stage 2: Load processed data, create dashboard-optimized datasets.
        
        Returns:
            bool: True if stage completed successfully
        """
        logging.info("="*60)
        logging.info("STAGE 2: DASHBOARD PREPARATION & OPTIMIZATION")
        logging.info("="*60)
        
        # Check if Stage 1 was completed
        if not self.check_stage1_completion():
            logging.error("Stage 1 must be completed before running Stage 2")
            return False
        
        try:
            # Load processed datasets
            logging.info("Loading processed datasets...")
            drvic_processed = self.load_processed_dataset("drvic2023_cleaned")
            hd_processed = self.load_processed_dataset("hd2023_cleaned")
            
            if drvic_processed is None or hd_processed is None:
                logging.error("Failed to load processed datasets")
                return False
            
            # Integrate datasets
            logging.info("Integrating datasets...")
            integrated_df = self.integrate_datasets(drvic_processed, hd_processed)
            
            # Create dashboard-optimized datasets
            logging.info("Creating dashboard-optimized datasets...")
            dashboard_datasets = {
                "institution_directory": self.create_institution_directory(hd_processed),
                "integrated_cost_data": integrated_df,
                "cost_scenarios": self.create_cost_scenario_table(integrated_df),
                "tuition_trends": self.create_tuition_trend_table(integrated_df)
            }
            
            # Save dashboard-ready datasets
            self.save_dashboard_datasets(dashboard_datasets)
            
            # Create comprehensive data dictionary
            self.create_data_dictionary(dashboard_datasets)
            
            # Generate summary report
            self.generate_pipeline_summary(dashboard_datasets)
            
            self.pipeline_state["stage2_completed"] = True
            self.pipeline_state["output_files"] = list(dashboard_datasets.keys())
            self.pipeline_state["last_run"] = datetime.now().isoformat()
            
            logging.info("STAGE 2 COMPLETED SUCCESSFULLY")
            return True
            
        except Exception as e:
            logging.error(f"STAGE 2 FAILED: {str(e)}")
            return False

    def check_stage1_completion(self) -> bool:
        """Check if Stage 1 processed files exist."""
        required_files = ["drvic2023_cleaned.csv", "hd2023_cleaned.csv"]
        
        for file in required_files:
            file_path = self.processed_dir / file
            if not file_path.exists():
                logging.error(f"Required processed file not found: {file_path}")
                return False
                
        return True

    def load_processed_dataset(self, dataset_name: str) -> Optional[pd.DataFrame]:
        """Load a processed dataset from processed/ directory."""
        try:
            csv_path = self.processed_dir / f"{dataset_name}.csv"
            
            if not csv_path.exists():
                logging.error(f"Processed file not found: {csv_path}")
                return None
                
            df = pd.read_csv(csv_path)
            logging.info(f"Loaded processed {dataset_name}: {len(df):,} rows")
            return df
            
        except Exception as e:
            logging.error(f"Error loading processed {dataset_name}: {str(e)}")
            return None

    def integrate_datasets(self, drvic_df: pd.DataFrame, hd_df: pd.DataFrame) -> pd.DataFrame:
        """Integrate DRVIC and HD datasets on UNITID."""
        logging.info("Integrating DRVIC and HD datasets...")
        
        # Select key columns from HD dataset
        hd_cols = ['UNITID', 'INSTNM', 'STABBR', 'Region', 'SECTOR', 'Institution_Type', 'Control']
        hd_subset = hd_df[hd_cols].copy()
        
        # Merge datasets
        integrated_df = pd.merge(drvic_df, hd_subset, on='UNITID', how='inner')
        
        logging.info(f"Integration complete: {len(integrated_df):,} institutions matched")
        logging.info(f"Lost {len(drvic_df) - len(integrated_df):,} institutions in merge")
        
        return integrated_df

    def create_institution_directory(self, hd_df: pd.DataFrame) -> pd.DataFrame:
        """Create clean institution directory for dashboard."""
        logging.info("Creating institution directory...")
        
        directory_cols = [
            'UNITID', 'INSTNM', 'STABBR', 'Region', 'SECTOR', 
            'Institution_Type', 'Control'
        ]
        
        # Add enrollment if available
        if 'EFALEVEL' in hd_df.columns:
            directory_cols.append('EFALEVEL')
            hd_df = hd_df.rename(columns={'EFALEVEL': 'Enrollment'})
        
        directory_df = hd_df[directory_cols].copy()
        
        # Remove duplicates and sort
        directory_df = directory_df.drop_duplicates(subset=['UNITID'])
        directory_df = directory_df.sort_values(['STABBR', 'INSTNM'])
        
        logging.info(f"Institution directory created: {len(directory_df):,} institutions")
        return directory_df

    def create_cost_scenario_table(self, df: pd.DataFrame) -> pd.DataFrame:
        """Create reshaped table for cost scenario analysis."""
        logging.info("Creating cost scenario analysis table...")
        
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
                        'Control': inst_row.get('Control', ''),
                        'Residency_Status': metadata['residency'],
                        'Living_Situation': metadata['living'],
                        'Cost_Scenario': f"{metadata['residency']}_{metadata['living']}",
                        'Total_Cost': inst_row[cost_var],
                        'Academic_Year': '2023-24'
                    }
                    scenario_records.append(record)
        
        scenario_df = pd.DataFrame(scenario_records)
        logging.info(f"Cost scenario table created: {len(scenario_df):,} scenarios")
        
        return scenario_df

    def create_tuition_trend_table(self, df: pd.DataFrame) -> pd.DataFrame:
        """Create table focused on tuition trends over time."""
        logging.info("Creating tuition trend analysis table...")
        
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
                        'Control': inst_row.get('Control', ''),
                        'Academic_Year': year,
                        'Year_Numeric': 2020 + i,
                        'Tuition_and_Fees': inst_row[tuition_var]
                    }
                    trend_records.append(record)
        
        trend_df = pd.DataFrame(trend_records)
        logging.info(f"Tuition trend table created: {len(trend_df):,} data points")
        
        return trend_df

    def save_dashboard_datasets(self, datasets: Dict[str, pd.DataFrame]):
        """Save dashboard-ready datasets to outputs/analysis_ready/."""
        logging.info("Saving dashboard-ready datasets...")
        
        for name, df in datasets.items():
            # Save as Excel (primary format for Power BI)
            excel_path = self.outputs_dir / f"{name}.xlsx"
            df.to_excel(excel_path, index=False)
            
            # Save as CSV (backup format)
            csv_path = self.outputs_dir / f"{name}.csv"
            df.to_csv(csv_path, index=False)
            
            logging.info(f"Saved {name}: {len(df):,} rows")
            logging.info(f"  Excel: {excel_path}")
            logging.info(f"  CSV: {csv_path}")

    def create_data_dictionary(self, datasets: Dict[str, pd.DataFrame]):
        """Create comprehensive data dictionary."""
        logging.info("Creating data dictionary...")
        
        data_dict = {
            "metadata": {
                "creation_date": datetime.now().isoformat(),
                "pipeline": "IPEDSDataPipeline (Two-Stage Architecture)",
                "source_data": "IPEDS DRVIC2023, HD2023",
                "datasets_included": list(datasets.keys()),
                "pipeline_stages": {
                    "stage1": "Raw → Processed (Cleaning & Standardization)",
                    "stage2": "Processed → Analysis Ready (Dashboard Optimization)"
                }
            },
            "datasets": {}
        }
        
        for dataset_name, df in datasets.items():
            dataset_info = {
                "description": self.get_dataset_description(dataset_name),
                "row_count": len(df),
                "column_count": len(df.columns),
                "columns": {}
            }
            
            # Add column information
            for col in df.columns:
                col_info = {
                    "data_type": str(df[col].dtype),
                    "non_null_count": int(df[col].notna().sum()),
                    "null_count": int(df[col].isna().sum())
                }
                
                # Add basic statistics for numeric columns
                if pd.api.types.is_numeric_dtype(df[col]):
                    col_info["statistics"] = {
                        "min": float(df[col].min()) if pd.notna(df[col].min()) else None,
                        "max": float(df[col].max()) if pd.notna(df[col].max()) else None,
                        "mean": float(df[col].mean()) if pd.notna(df[col].mean()) else None,
                        "median": float(df[col].median()) if pd.notna(df[col].median()) else None
                    }
                
                dataset_info["columns"][col] = col_info
            
            data_dict["datasets"][dataset_name] = dataset_info
        
        # Save data dictionary
        dict_path = self.outputs_dir / "data_dictionary.json"
        with open(dict_path, 'w') as f:
            json.dump(data_dict, f, indent=2)
            
        logging.info(f"Data dictionary saved: {dict_path}")

    def get_dataset_description(self, dataset_name: str) -> str:
        """Get description for each dataset."""
        descriptions = {
            "institution_directory": "Clean directory of all institutions with basic characteristics",
            "integrated_cost_data": "Integrated cost and institutional data with all variables",
            "cost_scenarios": "Reshaped cost data for scenario analysis (8 scenarios per institution)",
            "tuition_trends": "Historical tuition data reshaped for trend analysis (2020-2024)"
        }
        return descriptions.get(dataset_name, "No description available")

    def generate_pipeline_summary(self, datasets: Dict[str, pd.DataFrame]):
        """Generate comprehensive pipeline execution summary."""
        logging.info("Generating pipeline summary...")
        
        summary_lines = [
            "IPEDS DATA PIPELINE - EXECUTION SUMMARY",
            "="*50,
            f"Pipeline completed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"Architecture: Two-Stage Pipeline (Raw -> Processed -> Analysis Ready)",
            "",
            "STAGE 1: DATA CLEANING & STANDARDIZATION",
            "-"*40,
            "[✓] Raw data loaded and validated",
            "[✓] Data quality rules applied",
            "[✓] Derived variables calculated",
            "[✓] Cleaned datasets saved to data/processed/",
            "",
            "STAGE 2: DASHBOARD PREPARATION & OPTIMIZATION",
            "-"*40,
            "[✓] Processed data integrated",
            "[✓] Dashboard-optimized datasets created",
            "[✓] Analysis-ready files saved to outputs/analysis_ready/",
            "",
            "OUTPUT DATASETS SUMMARY",
            "-"*30
        ]
        
        for name, df in datasets.items():
            summary_lines.extend([
                f"{name}:",
                f"  Rows: {len(df):,}",
                f"  Columns: {len(df.columns)}",
                f"  Files: {name}.xlsx, {name}.csv",
                ""
            ])
        
        summary_lines.extend([
            "PIPELINE STATUS: [✓] COMPLETED SUCCESSFULLY",
            "Ready for Power BI dashboard development!",
            "",
            "Next steps:",
            "1. Open Power BI Desktop",
            "2. Follow setup guide: dashboards/POWER_BI_SETUP.md",
            "3. Import datasets from outputs/analysis_ready/",
            ""
        ])
        
        summary_text = "\n".join(summary_lines)
        
        # Save summary
        summary_path = self.outputs_dir / "pipeline_summary.txt"
        with open(summary_path, 'w', encoding='utf-8') as f:
            f.write(summary_text)
            
        logging.info(f"Pipeline summary saved: {summary_path}")
        print("\n" + summary_text)

    # ==========================================================================
    # PIPELINE CONTROL & EXECUTION
    # ==========================================================================

    def run_full_pipeline(self) -> bool:
        """Run complete two-stage pipeline."""
        logging.info("Starting complete IPEDS data pipeline...")
        
        # Run Stage 1
        if not self.run_stage1_data_cleaning():
            logging.error("Pipeline failed at Stage 1")
            return False
        
        # Run Stage 2
        if not self.run_stage2_dashboard_preparation():
            logging.error("Pipeline failed at Stage 2")
            return False
        
        logging.info("COMPLETE PIPELINE EXECUTED SUCCESSFULLY!")
        return True

    def run_stage1_only(self) -> bool:
        """Run only Stage 1 (data cleaning)."""
        return self.run_stage1_data_cleaning()

    def run_stage2_only(self) -> bool:
        """Run only Stage 2 (dashboard preparation)."""
        return self.run_stage2_dashboard_preparation()

    def get_pipeline_status(self) -> Dict:
        """Get current pipeline execution status."""
        return self.pipeline_state.copy()


def main():
    """Main execution function."""
    print("IPEDS Data Pipeline - Two-Stage Architecture")
    print("="*50)
    
    # Initialize pipeline
    pipeline = IPEDSDataPipeline()
    
    # Run complete pipeline
    success = pipeline.run_full_pipeline()
    
    if success:
        print("\n🎉 Pipeline completed successfully!")
        print("Ready for Power BI dashboard development!")
    else:
        print("\n❌ Pipeline failed. Check logs for details.")
    
    return success


if __name__ == "__main__":
    main()