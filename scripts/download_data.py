"""
IPEDS Data Download Script
==========================

This script downloads IPEDS datasets for higher education cost analysis.

Target Datasets:
- DRVIC2023: Derived variables for institutional characteristics 
- HD2023: Institutional directory information
- SFAV2223: Military servicemembers and veteran benefits data

Author: Data Analysis Team
Date: October 2025
"""

import requests
import pandas as pd
from pathlib import Path
import time
from tqdm import tqdm
import zipfile
import logging
from typing import Optional, Dict, List


def setup_logging(log_file: Path) -> logging.Logger:
    """Setup logging configuration."""
    logger = logging.getLogger('ipeds_downloader')
    logger.setLevel(logging.INFO)
    
    # Create formatter
    formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s'
    )
    
    # File handler
    file_handler = logging.FileHandler(log_file)
    file_handler.setFormatter(formatter)
    logger.addHandler(file_handler)
    
    # Console handler
    console_handler = logging.StreamHandler()
    console_handler.setFormatter(formatter)
    logger.addHandler(console_handler)
    
    return logger

class IPEDSDataDownloader:
    """
    Comprehensive IPEDS data downloader with validation and error handling.
    """
    
    def __init__(self, base_dir: Optional[str] = None):
        """Initialize the downloader with project directories."""
        if base_dir is None:
            base_dir = str(Path(__file__).parent.parent)
        
        self.base_dir = Path(base_dir)
        self.raw_data_dir = self.base_dir / "data" / "raw"
        self.raw_data_dir.mkdir(parents=True, exist_ok=True)
        
        # Setup logger
        self.logger = logging.getLogger(__name__)
        
        # Setup file handler for this session
        log_file = self.base_dir / "documentation" / "download_log.txt"
        self.base_dir.joinpath("documentation").mkdir(exist_ok=True)
        
        file_handler = logging.FileHandler(log_file)
        file_handler.setFormatter(
            logging.Formatter('%(asctime)s - %(levelname)s - %(message)s')
        )
        self.logger.addHandler(file_handler)
        
        # IPEDS Data Center URLs and file specifications
        self.base_url = "https://nces.ed.gov/ipeds/datacenter/"
        
        # Dataset specifications with expected file sizes and checksums
        self.datasets = {
            "DRVIC2023": {
                "filename": "DRVIC2023.xlsx",
                "dict_filename": "DRVIC2023_Dict.xlsx", 
                "url": "https://nces.ed.gov/ipeds/datacenter/data/DRVIC2023.zip",
                "description": "Derived variables for institutional characteristics (cost data)",
                "expected_size_mb": 79,
                "key_variables": ["UNITID", "TUFEYR0", "TUFEYR1", "TUFEYR2", "TUFEYR3", 
                                "CINDON", "CINSON", "COTSON", "CINDOFF", "CINSOFF", 
                                "COTSOFF", "CINDFAM", "CINSFAM", "COTSFAM"]
            },
            "HD2023": {
                "filename": "HD2023.xlsx",
                "dict_filename": "HD2023_Dict.xlsx",
                "url": "https://nces.ed.gov/ipeds/datacenter/data/HD2023.zip",
                "description": "Institutional directory information",
                "expected_size_mb": 75,
                "key_variables": ["UNITID", "INSTNM", "STABBR", "SECTOR", "ICLEVEL"]
            },
            "SFAV2223": {
                "filename": "SFAV2223.xlsx", 
                "dict_filename": "SFAV2223_Dict.xlsx",
                "url": "https://nces.ed.gov/ipeds/datacenter/data/SFAV2223.zip",
                "description": "Military servicemembers and veteran benefits data",
                "expected_size_mb": 25,
                "key_variables": ["UNITID", "VETBEN", "MILBEN"]
            }
        }
        
        logger.info("IPEDS Data Downloader initialized")
        logger.info(f"Raw data directory: {self.raw_data_dir}")

    def download_file(self, url: str, local_path: Path, description: str = "") -> bool:
        """
        Download a file with progress tracking and validation.
        
        Args:
            url: URL to download from
            local_path: Local path to save the file
            description: Description for progress bar
            
        Returns:
            bool: True if download successful, False otherwise
        """
        try:
            logger.info(f"Starting download: {description}")
            logger.info(f"URL: {url}")
            logger.info(f"Destination: {local_path}")
            
            # Make request with proper headers
            headers = {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
            }
            
            response = requests.get(url, headers=headers, stream=True, timeout=30)
            response.raise_for_status()
            
            # Get file size for progress bar
            total_size = int(response.headers.get('content-length', 0))
            
            # Download with progress bar
            with open(local_path, 'wb') as file:
                with tqdm(
                    total=total_size, 
                    unit='B', 
                    unit_scale=True, 
                    desc=description[:30]
                ) as pbar:
                    for chunk in response.iter_content(chunk_size=8192):
                        if chunk:
                            file.write(chunk)
                            pbar.update(len(chunk))
            
            logger.success(f"Successfully downloaded: {local_path}")
            return True
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Download failed for {url}: {e}")
            return False
        except Exception as e:
            logger.error(f"Unexpected error downloading {url}: {e}")
            return False

    def extract_zip_file(self, zip_path: Path, extract_dir: Path) -> bool:
        """
        Extract ZIP file and organize contents.
        
        Args:
            zip_path: Path to ZIP file
            extract_dir: Directory to extract to
            
        Returns:
            bool: True if extraction successful, False otherwise
        """
        try:
            logger.info(f"Extracting: {zip_path}")
            
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(extract_dir)
            
            logger.success(f"Successfully extracted: {zip_path}")
            return True
            
        except zipfile.BadZipFile as e:
            logger.error(f"Bad ZIP file {zip_path}: {e}")
            return False
        except Exception as e:
            logger.error(f"Error extracting {zip_path}: {e}")
            return False

    def validate_file_size(self, file_path: Path, expected_size_mb: int, tolerance: float = 0.3) -> bool:
        """
        Validate downloaded file size against expected size.
        
        Args:
            file_path: Path to file to validate
            expected_size_mb: Expected file size in MB
            tolerance: Tolerance for size difference (as fraction)
            
        Returns:
            bool: True if file size is within tolerance, False otherwise
        """
        try:
            actual_size_mb = file_path.stat().st_size / (1024 * 1024)
            size_diff = abs(actual_size_mb - expected_size_mb) / expected_size_mb
            
            if size_diff <= tolerance:
                logger.success(f"File size validation passed: {file_path} ({actual_size_mb:.1f} MB)")
                return True
            else:
                logger.warning(f"File size validation failed: {file_path}")
                logger.warning(f"Expected: {expected_size_mb} MB, Actual: {actual_size_mb:.1f} MB")
                return False
                
        except Exception as e:
            logger.error(f"Error validating file size for {file_path}: {e}")
            return False

    def validate_excel_structure(self, file_path: Path, expected_variables: list) -> bool:
        """
        Validate Excel file structure and key variables.
        
        Args:
            file_path: Path to Excel file
            expected_variables: List of expected column names
            
        Returns:
            bool: True if structure is valid, False otherwise
        """
        try:
            logger.info(f"Validating Excel structure: {file_path}")
            
            # Read first few rows to check structure
            df = pd.read_excel(file_path, nrows=5)
            
            # Check if key variables exist
            missing_vars = [var for var in expected_variables if var not in df.columns]
            
            if missing_vars:
                logger.warning(f"Missing expected variables in {file_path}: {missing_vars}")
                return False
            
            logger.success(f"Excel structure validation passed: {file_path}")
            logger.info(f"Found {len(df.columns)} columns, {len(df)} rows (sample)")
            
            return True
            
        except Exception as e:
            logger.error(f"Error validating Excel structure for {file_path}: {e}")
            return False

    def download_dataset(self, dataset_name: str) -> bool:
        """
        Download and validate a specific dataset.
        
        Args:
            dataset_name: Name of dataset to download (e.g., 'DRVIC2023')
            
        Returns:
            bool: True if download and validation successful, False otherwise
        """
        if dataset_name not in self.datasets:
            logger.error(f"Unknown dataset: {dataset_name}")
            return False
        
        dataset_info = self.datasets[dataset_name]
        
        # Create dataset-specific directory
        dataset_dir = self.raw_data_dir / dataset_name
        dataset_dir.mkdir(exist_ok=True)
        
        # Download ZIP file
        zip_path = dataset_dir / f"{dataset_name}.zip"
        success = self.download_file(
            dataset_info["url"], 
            zip_path, 
            f"Downloading {dataset_name}"
        )
        
        if not success:
            return False
        
        # Extract ZIP file
        extract_success = self.extract_zip_file(zip_path, dataset_dir)
        if not extract_success:
            return False
        
        # Find and validate the main Excel file
        excel_files = list(dataset_dir.glob("*.xlsx"))
        data_file = None
        dict_file = None
        
        for file in excel_files:
            if "dict" in file.name.lower():
                dict_file = file
            else:
                data_file = file
        
        if data_file is None:
            logger.error(f"No data Excel file found for {dataset_name}")
            return False
        
        # Validate file size
        size_valid = self.validate_file_size(
            data_file, 
            dataset_info["expected_size_mb"]
        )
        
        # Validate Excel structure
        structure_valid = self.validate_excel_structure(
            data_file, 
            dataset_info["key_variables"]
        )
        
        if size_valid and structure_valid:
            logger.success(f"Dataset {dataset_name} downloaded and validated successfully")
            
            # Create summary
            self.create_download_summary(dataset_name, data_file, dict_file)
            return True
        else:
            logger.error(f"Validation failed for dataset {dataset_name}")
            return False

    def create_download_summary(self, dataset_name: str, data_file: Path, dict_file: Path = None):
        """Create a summary of the downloaded dataset."""
        try:
            # Read basic info about the dataset
            df = pd.read_excel(data_file, nrows=10)
            
            summary = {
                "dataset": dataset_name,
                "data_file": str(data_file),
                "dict_file": str(dict_file) if dict_file else "Not found",
                "file_size_mb": data_file.stat().st_size / (1024 * 1024),
                "columns": len(df.columns),
                "sample_columns": list(df.columns[:10]),
                "download_timestamp": pd.Timestamp.now().isoformat()
            }
            
            # Save summary
            summary_path = self.raw_data_dir / f"{dataset_name}_download_summary.json"
            pd.Series(summary).to_json(summary_path, indent=2)
            
            logger.info(f"Download summary saved: {summary_path}")
            
        except Exception as e:
            logger.error(f"Error creating download summary for {dataset_name}: {e}")

    def download_all_datasets(self) -> dict:
        """
        Download all required datasets.
        
        Returns:
            dict: Summary of download results for each dataset
        """
        logger.info("Starting download of all IPEDS datasets")
        results = {}
        
        for dataset_name in self.datasets.keys():
            logger.info(f"\n{'='*50}")
            logger.info(f"Processing dataset: {dataset_name}")
            logger.info(f"{'='*50}")
            
            success = self.download_dataset(dataset_name)
            results[dataset_name] = {
                "success": success,
                "timestamp": pd.Timestamp.now().isoformat()
            }
            
            if success:
                logger.success(f"✓ {dataset_name} completed successfully")
            else:
                logger.error(f"✗ {dataset_name} failed")
            
            # Brief pause between downloads
            time.sleep(2)
        
        # Create overall summary
        self.create_overall_summary(results)
        
        return results

    def create_overall_summary(self, results: dict):
        """Create an overall summary of all downloads."""
        summary_path = self.raw_data_dir / "download_summary.json"
        
        summary = {
            "download_session": {
                "timestamp": pd.Timestamp.now().isoformat(),
                "total_datasets": len(results),
                "successful_downloads": sum(1 for r in results.values() if r["success"]),
                "failed_downloads": sum(1 for r in results.values() if not r["success"])
            },
            "datasets": results
        }
        
        pd.Series(summary).to_json(summary_path, indent=2)
        logger.info(f"Overall download summary saved: {summary_path}")

    def check_existing_files(self) -> dict:
        """Check which datasets are already downloaded."""
        existing = {}
        
        for dataset_name in self.datasets.keys():
            dataset_dir = self.raw_data_dir / dataset_name
            
            if dataset_dir.exists():
                excel_files = list(dataset_dir.glob("*.xlsx"))
                data_files = [f for f in excel_files if "dict" not in f.name.lower()]
                
                if data_files:
                    existing[dataset_name] = {
                        "path": str(data_files[0]),
                        "size_mb": data_files[0].stat().st_size / (1024 * 1024),
                        "modified": pd.Timestamp.fromtimestamp(data_files[0].stat().st_mtime).isoformat()
                    }
        
        return existing


def main():
    """Main execution function."""
    print("IPEDS Data Downloader")
    print("=" * 50)
    
    # Initialize downloader
    downloader = IPEDSDataDownloader()
    
    # Check existing files
    existing = downloader.check_existing_files()
    if existing:
        print(f"\nFound {len(existing)} existing datasets:")
        for name, info in existing.items():
            print(f"  ✓ {name}: {info['size_mb']:.1f} MB")
        
        response = input("\nDownload all datasets anyway? (y/n): ")
        if response.lower() != 'y':
            print("Download cancelled.")
            return
    
    # Download all datasets
    print("\nStarting download process...")
    results = downloader.download_all_datasets()
    
    # Print final summary
    print("\n" + "=" * 50)
    print("Download Summary")
    print("=" * 50)
    
    successful = sum(1 for r in results.values() if r["success"])
    total = len(results)
    
    print(f"Total datasets: {total}")
    print(f"Successful: {successful}")
    print(f"Failed: {total - successful}")
    
    for name, result in results.items():
        status = "✓ SUCCESS" if result["success"] else "✗ FAILED"
        print(f"  {name}: {status}")
    
    if successful == total:
        print("\n🎉 All datasets downloaded successfully!")
        print("Next steps:")
        print("1. Run data validation: python scripts/validate_data.py")
        print("2. Prepare datasets: python scripts/prepare_data.py")
    else:
        print(f"\n⚠️  {total - successful} datasets failed to download")
        print("Check the log files for details and retry failed downloads.")


if __name__ == "__main__":
    main()