"""
Quick IPEDS Data Downloader - Get Missing Files
Downloads only the files we still need: DRVIC2023 and HD2023
"""
import requests
import zipfile
from pathlib import Path
from tqdm import tqdm

def download_file(url, local_path, description=""):
    """Download with progress bar"""
    print(f"Downloading: {description}")
    
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'}
    response = requests.get(url, headers=headers, stream=True, timeout=30)
    response.raise_for_status()
    
    total_size = int(response.headers.get('content-length', 0))
    
    with open(local_path, 'wb') as file:
        with tqdm(total=total_size, unit='B', unit_scale=True, desc=description[:30]) as pbar:
            for chunk in response.iter_content(chunk_size=8192):
                if chunk:
                    file.write(chunk)
                    pbar.update(len(chunk))
    
    print(f"✅ Downloaded: {local_path.name}")

def extract_zip(zip_path, extract_dir):
    """Extract ZIP file"""
    print(f"Extracting: {zip_path.name}")
    
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(extract_dir)
    
    print(f"✅ Extracted to: {extract_dir}")

def main():
    # Setup directories
    base_dir = Path("d:/Dashboard projects/IPEDS_Analysis")
    raw_dir = base_dir / "data" / "raw"
    
    print("IPEDS Missing Data Downloader")
    print("=" * 50)
    print(f"Download directory: {raw_dir}")
    print()
    
    # Files we need to download
    downloads = [
        {
            "name": "DRVIC2023",
            "url": "https://nces.ed.gov/ipeds/datacenter/data/DRVIC2023.zip",
            "description": "Cost of attendance data (CRITICAL)"
        },
        {
            "name": "HD2023", 
            "url": "https://nces.ed.gov/ipeds/datacenter/data/HD2023.zip",
            "description": "Institutional directory data (REQUIRED)"
        }
    ]
    
    success_count = 0
    
    for dataset in downloads:
        print(f"Processing: {dataset['name']}")
        print("-" * 30)
        
        # Create dataset directory
        dataset_dir = raw_dir / dataset['name']
        dataset_dir.mkdir(exist_ok=True)
        
        # Download ZIP
        zip_path = dataset_dir / f"{dataset['name']}.zip"
        
        try:
            download_file(dataset['url'], zip_path, dataset['description'])
            extract_zip(zip_path, dataset_dir)
            
            # Check for Excel files
            excel_files = list(dataset_dir.glob("*.xlsx"))
            data_files = [f for f in excel_files if "dict" not in f.name.lower()]
            
            if data_files:
                print(f"✅ Found data file: {data_files[0].name}")
                success_count += 1
            else:
                print(f"⚠️ No Excel data file found")
            
        except Exception as e:
            print(f"❌ Error downloading {dataset['name']}: {e}")
        
        print()
    
    # Summary
    print("=" * 50)
    print("Download Summary")
    print("=" * 50)
    print(f"Successful downloads: {success_count}/2")
    
    if success_count == 2:
        print("\n🎉 All required data downloaded!")
        print("\nNext steps:")
        print("1. Run: python scripts/validate_data.py")
        print("2. Run: python scripts/prepare_data.py") 
        print("3. Start dashboard development!")
    else:
        print(f"\n⚠️ {2 - success_count} downloads failed")
        print("Check network connection and retry")

if __name__ == "__main__":
    main()