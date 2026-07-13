"""
Check if file is compressed or check first bytes
"""

from pathlib import Path
import zipfile

csv_path = Path(__file__).parent / "dataset_ulasan_renz_beautycare.csv"

print(f"File: {csv_path}")
print(f"File size: {csv_path.stat().st_size} bytes")

# Read first bytes
with open(csv_path, 'rb') as f:
    header = f.read(20)

print(f"\nFirst 20 bytes (hex): {header.hex()}")
print(f"First 4 bytes: {header[:4]}")

# Check if it's a ZIP file
if header[:2] == b'PK':
    print("\n⚠️  File appears to be ZIP format (PK header)")
    print("\nAttempting to extract as ZIP...")
    try:
        with zipfile.ZipFile(csv_path, 'r') as zf:
            print(f"✓ ZIP archive found!")
            print(f"  Files in archive: {zf.namelist()}")
            
            # List contents
            for name in zf.namelist():
                info = zf.getinfo(name)
                print(f"  - {name} ({info.file_size} bytes)")
    except Exception as e:
        print(f"✗ Error: {e}")
else:
    print("\n✓ File is not ZIP format")
