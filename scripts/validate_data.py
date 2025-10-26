"""
IPEDS Data Validation Module
============================

Comprehensive data quality assessment for IPEDS datasets.
Validates file integrity, data coverage, and statistical ranges.
"""

import pandas as pd
import numpy as np
from pathlib import Path
import json
from typing import Dict, List, Tuple, Optional


class IPEDSDataValidator:
    """Validates IPEDS datasets for quality and completeness."""
    
    def __init__(self, base_dir=None):
        if base_dir is None:
            base_dir = Path(__file__).parent.parent
        else:
            base_dir = Path(base_dir)
            
        self.base_dir = base_dir
        self.raw_data_dir = self.base_dir / "data" / "raw"
        self.doc_dir = self.base_dir / "documentation"
        self.doc_dir.mkdir(exist_ok=True)
        
        # Expected data specifications from IPEDS documentation
        self.expected_stats = {
            "DRVIC2023": {
                "tuition_variables": {
                    "TUFEYR0": {"n": 3376, "mean": 16356, "min": 480, "max": 61671},
                    "TUFEYR1": {"n": 3394, "mean": 16668, "min": 480, "max": 63583},
                    "TUFEYR2": {"n": 3404, "mean": 17181, "min": 480, "max": 66490},
                    "TUFEYR3": {"n": 3419, "mean": 17665, "min": 600, "max": 69330}
                },
                "cost_variables": {
                    "CINDON": {"n": 1959, "mean": 40189, "min": 9010, "max": 93512},
                    "CINSON": {"n": 1959, "mean": 40260, "min": 9010, "max": 93512},
                    "COTSON": {"n": 1959, "mean": 44005, "min": 9010, "max": 93512},
                    "CINDOFF": {"n": 3352, "mean": 35463, "min": 3601, "max": 93512},
                    "CINSOFF": {"n": 3352, "mean": 35661, "min": 3601, "max": 93512},
                    "COTSOFF": {"n": 3352, "mean": 38971, "min": 3601, "max": 93512},
                    "CINDFAM": {"n": 3356, "mean": 23362, "min": 1600, "max": 78678},
                    "CINSFAM": {"n": 3356, "mean": 23560, "min": 1600, "max": 78678},
                    "COTSFAM": {"n": 3356, "mean": 26874, "min": 1600, "max": 78678}
                },
                "required_columns": [
                    "UNITID", "TUFEYR0", "TUFEYR1", "TUFEYR2", "TUFEYR3",
                    "CINDON", "CINSON", "COTSON", "CINDOFF", "CINSOFF", 
                    "COTSOFF", "CINDFAM", "CINSFAM", "COTSFAM"
                ]
            },
            "HD2023": {
                "required_columns": ["UNITID", "INSTNM", "STABBR", "SECTOR"],
                "expected_institutions": 3400  # Approximate
            },
            "SFAV2223": {
                "required_columns": ["UNITID"],
                "expected_institutions": 3000  # Approximate
            }
        }

    def load_dataset(self, dataset_name: str) -> Optional[pd.DataFrame]:
        """Load a dataset from the raw data directory."""
        try:
            dataset_dir = self.raw_data_dir / dataset_name
            
            # Find the Excel data file (not dictionary)
            excel_files = list(dataset_dir.glob("*.xlsx"))
            data_files = [f for f in excel_files if "dict" not in f.name.lower()]
            
            if not data_files:
                print(f"No Excel data file found for {dataset_name}")
                return None
            
            data_file = data_files[0]
            print(f"Loading {dataset_name} from: {data_file}")
            
            df = pd.read_excel(data_file)
            print(f"Loaded {len(df)} rows, {len(df.columns)} columns")
            
            return df
            
        except Exception as e:
            print(f"Error loading {dataset_name}: {e}")
            return None

    def validate_columns(self, df: pd.DataFrame, dataset_name: str) -> Dict:
        """Validate that required columns exist."""
        results = {"status": "pass", "issues": []}
        
        if dataset_name not in self.expected_stats:
            results["status"] = "warning"
            results["issues"].append(f"No validation specs for {dataset_name}")
            return results
        
        required_cols = self.expected_stats[dataset_name]["required_columns"]
        missing_cols = [col for col in required_cols if col not in df.columns]
        
        if missing_cols:
            results["status"] = "fail"
            results["issues"].append(f"Missing columns: {missing_cols}")
        
        # Check for extra columns that might be useful
        extra_cols = [col for col in df.columns if col not in required_cols]
        if extra_cols:
            results["extra_columns"] = extra_cols[:10]  # First 10 extra cols
        
        results["found_columns"] = len(df.columns)
        results["required_columns"] = len(required_cols)
        
        return results

    def validate_statistics(self, df: pd.DataFrame, dataset_name: str) -> Dict:
        """Validate statistical properties against expected values."""
        results = {"status": "pass", "variables": {}}
        
        if dataset_name != "DRVIC2023":
            return results  # Only validate stats for DRVIC2023
        
        # Check tuition variables
        tuition_vars = self.expected_stats["DRVIC2023"]["tuition_variables"]
        for var, expected in tuition_vars.items():
            if var in df.columns:
                actual = self.calculate_stats(df[var])
                validation = self.compare_stats(actual, expected, var)
                results["variables"][var] = validation
                
                if validation["status"] != "pass":
                    results["status"] = "warning"
        
        # Check cost variables  
        cost_vars = self.expected_stats["DRVIC2023"]["cost_variables"]
        for var, expected in cost_vars.items():
            if var in df.columns:
                actual = self.calculate_stats(df[var])
                validation = self.compare_stats(actual, expected, var)
                results["variables"][var] = validation
                
                if validation["status"] != "pass":
                    results["status"] = "warning"
        
        return results

    def calculate_stats(self, series: pd.Series) -> Dict:
        """Calculate basic statistics for a series."""
        # Remove missing values for calculation
        clean_series = series.dropna()
        
        if len(clean_series) == 0:
            return {
                "n": 0, "mean": None, "min": None, "max": None,
                "missing_count": len(series), "missing_pct": 100.0
            }
        
        return {
            "n": len(clean_series),
            "mean": round(clean_series.mean(), 0),
            "min": clean_series.min(),
            "max": clean_series.max(),
            "missing_count": len(series) - len(clean_series),
            "missing_pct": round((len(series) - len(clean_series)) / len(series) * 100, 1)
        }

    def compare_stats(self, actual: Dict, expected: Dict, var_name: str) -> Dict:
        """Compare actual vs expected statistics."""
        result = {"status": "pass", "issues": [], "actual": actual, "expected": expected}
        
        # Check sample size (allow 10% tolerance)
        if actual["n"] > 0:
            n_diff_pct = abs(actual["n"] - expected["n"]) / expected["n"]
            if n_diff_pct > 0.1:
                result["status"] = "warning"
                result["issues"].append(
                    f"Sample size difference: expected {expected['n']}, "
                    f"got {actual['n']} ({n_diff_pct:.1%})"
                )
        
        # Check mean (allow 15% tolerance)
        if actual["mean"] is not None:
            mean_diff_pct = abs(actual["mean"] - expected["mean"]) / expected["mean"]
            if mean_diff_pct > 0.15:
                result["status"] = "warning"
                result["issues"].append(
                    f"Mean difference: expected {expected['mean']}, "
                    f"got {actual['mean']} ({mean_diff_pct:.1%})"
                )
        
        # Check if values are within expected range
        if actual["min"] is not None and actual["max"] is not None:
            if actual["min"] < expected["min"] * 0.8:
                result["status"] = "warning"
                result["issues"].append(
                    f"Minimum value too low: {actual['min']} vs expected ~{expected['min']}"
                )
            
            if actual["max"] > expected["max"] * 1.2:
                result["status"] = "warning"
                result["issues"].append(
                    f"Maximum value too high: {actual['max']} vs expected ~{expected['max']}"
                )
        
        return result

    def validate_logical_consistency(self, df: pd.DataFrame) -> Dict:
        """Validate logical relationships in the data."""
        results = {"status": "pass", "issues": []}
        
        # Check that out-of-state costs >= in-state costs >= in-district costs
        cost_checks = [
            ("COTSON", "CINSON", "On-campus: Out-of-state >= In-state"),
            ("CINSON", "CINDON", "On-campus: In-state >= In-district"),
            ("COTSOFF", "CINSOFF", "Off-campus: Out-of-state >= In-state"),
            ("CINSOFF", "CINDOFF", "Off-campus: In-state >= In-district"),
            ("COTSFAM", "CINSFAM", "With family: Out-of-state >= In-state"),
            ("CINSFAM", "CINDFAM", "With family: In-state >= In-district")
        ]
        
        for higher_col, lower_col, description in cost_checks:
            if higher_col in df.columns and lower_col in df.columns:
                # Compare only rows where both values exist
                mask = df[higher_col].notna() & df[lower_col].notna()
                comparison_data = df[mask]
                
                if len(comparison_data) > 0:
                    violations = comparison_data[
                        comparison_data[higher_col] < comparison_data[lower_col]
                    ]
                    
                    if len(violations) > 0:
                        violation_pct = len(violations) / len(comparison_data) * 100
                        results["issues"].append(
                            f"{description}: {len(violations)} violations "
                            f"({violation_pct:.1f}%) of {len(comparison_data)} comparisons"
                        )
                        
                        if violation_pct > 5:  # More than 5% violations
                            results["status"] = "warning"
        
        # Check tuition trend (should generally increase over time)
        tuition_vars = ["TUFEYR0", "TUFEYR1", "TUFEYR2", "TUFEYR3"]
        available_tuition = [var for var in tuition_vars if var in df.columns]
        
        if len(available_tuition) >= 2:
            for i in range(len(available_tuition) - 1):
                current_var = available_tuition[i]
                next_var = available_tuition[i + 1]
                
                mask = df[current_var].notna() & df[next_var].notna()
                comparison_data = df[mask]
                
                if len(comparison_data) > 0:
                    decreases = comparison_data[
                        comparison_data[next_var] < comparison_data[current_var]
                    ]
                    
                    if len(decreases) > 0:
                        decrease_pct = len(decreases) / len(comparison_data) * 100
                        results["issues"].append(
                            f"Tuition decrease {current_var} to {next_var}: "
                            f"{len(decreases)} cases ({decrease_pct:.1f}%)"
                        )
        
        return results

    def validate_missing_data_patterns(self, df: pd.DataFrame) -> Dict:
        """Analyze missing data patterns."""
        results = {"missing_summary": {}, "patterns": []}
        
        # Calculate missing percentages for each column
        for col in df.columns:
            missing_count = df[col].isna().sum()
            missing_pct = missing_count / len(df) * 100
            
            if missing_pct > 0:
                results["missing_summary"][col] = {
                    "count": missing_count,
                    "percentage": round(missing_pct, 1)
                }
        
        # Check for systematic missing patterns
        # On-campus costs should be missing for institutions without housing
        on_campus_vars = ["CINDON", "CINSON", "COTSON"]
        available_on_campus = [var for var in on_campus_vars if var in df.columns]
        
        if available_on_campus:
            # Check if missing patterns are consistent across on-campus variables
            missing_mask = df[available_on_campus[0]].isna()
            for var in available_on_campus[1:]:
                if not df[var].isna().equals(missing_mask):
                    results["patterns"].append(
                        f"Inconsistent missing pattern for on-campus variable: {var}"
                    )
        
        return results

    def validate_dataset(self, dataset_name: str) -> Dict:
        """Run complete validation for a dataset."""
        print(f"\nValidating dataset: {dataset_name}")
        print("=" * 50)
        
        # Load dataset
        df = self.load_dataset(dataset_name)
        if df is None:
            return {"status": "fail", "error": "Could not load dataset"}
        
        # Run all validation checks
        validation_results = {
            "dataset": dataset_name,
            "total_rows": len(df),
            "total_columns": len(df.columns),
            "validation_timestamp": pd.Timestamp.now().isoformat()
        }
        
        # Column validation
        print("Checking required columns...")
        col_validation = self.validate_columns(df, dataset_name)
        validation_results["columns"] = col_validation
        
        # Statistical validation (for DRVIC2023)
        if dataset_name == "DRVIC2023":
            print("Validating statistical properties...")
            stat_validation = self.validate_statistics(df, dataset_name)
            validation_results["statistics"] = stat_validation
            
            print("Checking logical consistency...")
            logic_validation = self.validate_logical_consistency(df)
            validation_results["logical_consistency"] = logic_validation
        
        # Missing data analysis
        print("Analyzing missing data patterns...")
        missing_validation = self.validate_missing_data_patterns(df)
        validation_results["missing_data"] = missing_validation
        
        # Overall status
        statuses = [
            validation_results.get("columns", {}).get("status", "pass"),
            validation_results.get("statistics", {}).get("status", "pass"),
            validation_results.get("logical_consistency", {}).get("status", "pass")
        ]
        
        if "fail" in statuses:
            validation_results["overall_status"] = "fail"
        elif "warning" in statuses:
            validation_results["overall_status"] = "warning"
        else:
            validation_results["overall_status"] = "pass"
        
        return validation_results

    def validate_all_datasets(self) -> Dict:
        """Validate all available datasets."""
        print("IPEDS Data Validation Report")
        print("=" * 60)
        
        datasets_to_validate = ["DRVIC2023", "HD2023", "SFAV2223"]
        all_results = {}
        
        for dataset_name in datasets_to_validate:
            dataset_dir = self.raw_data_dir / dataset_name
            
            if dataset_dir.exists():
                results = self.validate_dataset(dataset_name)
                all_results[dataset_name] = results
                
                # Print summary
                status = results.get("overall_status", "unknown")
                rows = results.get("total_rows", "?")
                cols = results.get("total_columns", "?")
                
                print(f"\n{dataset_name}: {status.upper()} ({rows} rows, {cols} cols)")
                
                # Print key issues
                if "columns" in results and results["columns"].get("issues"):
                    for issue in results["columns"]["issues"]:
                        print(f"  Column issue: {issue}")
                
                if "logical_consistency" in results and results["logical_consistency"].get("issues"):
                    for issue in results["logical_consistency"]["issues"]:
                        print(f"  Logic issue: {issue}")
                
            else:
                print(f"\n{dataset_name}: NOT FOUND")
                all_results[dataset_name] = {
                    "status": "fail", 
                    "error": "Dataset directory not found"
                }
        
        # Save validation report
        report_path = self.doc_dir / "validation_report.json"
        with open(report_path, 'w') as f:
            json.dump(all_results, f, indent=2)
        
        print(f"\nFull validation report saved to: {report_path}")
        
        return all_results

    def create_summary_report(self, validation_results: Dict) -> str:
        """Create a human-readable summary report."""
        report_lines = ["IPEDS Data Validation Summary", "=" * 40, ""]
        
        for dataset_name, results in validation_results.items():
            if "error" in results:
                report_lines.append(f"{dataset_name}: FAILED - {results['error']}")
                continue
            
            status = results.get("overall_status", "unknown").upper()
            rows = results.get("total_rows", "?")
            cols = results.get("total_columns", "?")
            
            report_lines.append(f"{dataset_name}: {status}")
            report_lines.append(f"  Rows: {rows}, Columns: {cols}")
            
            # Add key findings
            if "statistics" in results:
                var_count = len(results["statistics"].get("variables", {}))
                if var_count > 0:
                    report_lines.append(f"  Validated {var_count} statistical variables")
            
            if "missing_data" in results:
                missing_vars = len(results["missing_data"].get("missing_summary", {}))
                if missing_vars > 0:
                    report_lines.append(f"  {missing_vars} variables have missing data")
            
            report_lines.append("")
        
        return "\n".join(report_lines)


def main():
    """Run validation on all datasets."""
    validator = IPEDSDataValidator()
    results = validator.validate_all_datasets()
    
    # Create and save summary report
    summary = validator.create_summary_report(results)
    summary_path = validator.doc_dir / "validation_summary.txt"
    
    with open(summary_path, 'w') as f:
        f.write(summary)
    
    print(f"\nSummary report saved to: {summary_path}")
    print("\nValidation complete!")


if __name__ == "__main__":
    main()