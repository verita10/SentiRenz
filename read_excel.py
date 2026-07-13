"""
Read data from Excel file (xlsx format masquerading as .csv)
"""

import sys
from pathlib import Path
import pandas as pd
import zipfile

PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

csv_path = Path(PROJECT_ROOT) / "dataset_ulasan_renz_beautycare.csv"

print(f"File: {csv_path.name}")
print(f"File type: Excel (.xlsx format renamed to .csv)")
print(f"File size: {csv_path.stat().st_size / 1024:.1f} KB")

# Try reading as Excel
print("\nAttempting to read as Excel file...")
try:
    df = pd.read_excel(csv_path)
    print(f"✓ Success! Rows: {len(df)}, Columns: {list(df.columns)}")
    
    print("\nColumn info:")
    print(f"  Columns: {list(df.columns)}")
    print(f"  Data types:")
    for col in df.columns:
        print(f"    - {col}: {df[col].dtype}")
    
    print("\nFirst 5 rows:")
    print(df.head().to_string())
    
    print(f"\nLabel distribution:")
    if 'label' in df.columns:
        print(df['label'].value_counts().to_string())
    elif len(df.columns) > 1 and 'sentiment' in df.columns[1].lower():
        print(df[df.columns[1]].value_counts().to_string())
    else:
        print("Last column distribution:")
        print(df[df.columns[-1]].value_counts().to_string())
        
except Exception as e:
    print(f"✗ Error: {e}")
    import traceback
    traceback.print_exc()
