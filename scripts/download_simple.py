"""
IPEDS Data Download Script - Clean Version
==========================================

Downloads IPEDS datasets for higher education cost analysis.
"""

import requests
import pandas as pd
from pathlib import Path
import time
from tqdm import tqdm
import zipfile


class IPEDSDownloader:
    """Simple IPEDS data downloader."""
    
    def __init__(self, base_dir=None):
        if base_dir is None:
            base_dir = Path(__file__).parent.parent
        else:
            base_dir = Path(base_dir)
            
        self.base_dir = base_dir
        self.raw_data_dir = self.base_dir / "data" / "raw"
        self.raw_data_dir.mkdir(parents=True, exist_ok=True)
        
        # Dataset URLs
        self.datasets = {
            "DRVIC2023": {
                "url": "https://nces.ed.gov/ipeds/datacenter/data/DRVIC2023.zip",
                "description": "Cost of attendance data"
            },
            "HD2023": {
                "url": "https://nces.ed.gov/ipeds/datacenter/data/HD2023.zip", 
                "description": "Institutional directory"
            },
            "SFAV2223": {
                "url": "https://nces.ed.gov/ipeds/datacenter/data/SFAV2223.zip",
                "description": "Military benefits data"
            }
        }

    def download_file(self, url, local_path, description=""):
        """Download a file with progress bar."""
        try:
            print(f"Downloading: {description}")
            
            headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
            response = requests.get(url, headers=headers, stream=True, timeout=30)
            response.raise_for_status()
            
            total_size = int(response.headers.get('content-length', 0))
            
            with open(local_path, 'wb') as file:
                with tqdm(total=total_size, unit='B', unit_scale=True, 
                         desc=description[:30]) as pbar:
                    for chunk in response.iter_content(chunk_size=8192):
                        if chunk:
                            file.write(chunk)
                            pbar.update(len(chunk))
            
            print(f"✓ Downloaded: {local_path}")
            return True
            
        except Exception as e:
            print(f"✗ Download failed: {e}")
            return False

    def extract_zip(self, zip_path, extract_dir):
        """Extract ZIP file."""
        try:
            print(f"Extracting: {zip_path.name}")
            
            with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                zip_ref.extractall(extract_dir)
            
            print(f"✓ Extracted: {zip_path.name}")
            return True
            
        except Exception as e:
            print(f"✗ Extraction failed: {e}")
            return False

    def download_dataset(self, dataset_name):
        """Download and extract a dataset."""
        if dataset_name not in self.datasets:
            print(f"Unknown dataset: {dataset_name}")
            return False
        
        dataset_info = self.datasets[dataset_name]
        
        # Create directory for this dataset
        dataset_dir = self.raw_data_dir / dataset_name
        dataset_dir.mkdir(exist_ok=True)
        
        # Download ZIP file
        zip_path = dataset_dir / f"{dataset_name}.zip"
        success = self.download_file(
            dataset_info["url"],
            zip_path,
            dataset_info["description"]
        )
        
        if not success:
            return False
        
        # Extract ZIP file
        extract_success = self.extract_zip(zip_path, dataset_dir)
        
        if extract_success:
            # Check if Excel file exists
            excel_files = list(dataset_dir.glob("*.xlsx"))
            data_files = [f for f in excel_files if "dict" not in f.name.lower()]
            
            if data_files:
                print(f"✓ Found data file: {data_files[0].name}")
                return True
            else:
                print(f"✗ No Excel data file found for {dataset_name}")
                return False
        
        return False

    def download_all(self):
        """Download all datasets."""
        print("IPEDS Data Downloader")
        print("=" * 50)
        print(f"Download directory: {self.raw_data_dir}")
        print()
        
        results = {}
        
        for dataset_name in self.datasets.keys():
            print(f"Processing: {dataset_name}")
            print("-" * 30)
            
            success = self.download_dataset(dataset_name)
            results[dataset_name] = success
            
            if success:
                print(f"✓ {dataset_name} completed successfully")
            else:
                print(f"✗ {dataset_name} failed")
            
            print()
            time.sleep(1)  # Brief pause between downloads
        
        # Summary
        print("=" * 50)
        print("Download Summary")
        print("=" * 50)
        
        successful = sum(results.values())
        total = len(results)
        
        print(f"Total datasets: {total}")
        print(f"Successful: {successful}")
        print(f"Failed: {total - successful}")
        
        for name, success in results.items():
            status = "✓ SUCCESS" if success else "✗ FAILED"
            print(f"  {name}: {status}")
        
        if successful == total:
            print("\n🎉 All datasets downloaded successfully!")
        else:
            print(f"\n⚠️ {total - successful} datasets failed")
        
        return results


def main():
    """Run the downloader."""
    downloader = IPEDSDownloader()
    downloader.download_all()


if __name__ == "__main__":
    main()