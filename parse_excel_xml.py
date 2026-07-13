"""
Extract data from Excel file by parsing XML directly
"""

import sys
from pathlib import Path
import zipfile
import xml.etree.ElementTree as ET
import pandas as pd

PROJECT_ROOT = Path(__file__).parent
csv_path = Path(PROJECT_ROOT) / "dataset_ulasan_renz_beautycare.csv"

print(f"File: {csv_path.name}")
print(f"Extracting data from Excel file...\n")

# Extract XML from zip
with zipfile.ZipFile(csv_path, 'r') as zf:
    # Read shared strings (contains all text values)
    shared_strings_xml = zf.read('xl/sharedStrings.xml')
    
    # Read worksheet data
    sheet_xml = zf.read('xl/worksheets/sheet1.xml')

# Parse shared strings
shared_strings = []
root = ET.fromstring(shared_strings_xml)
ns = {'ss': 'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}

for si in root.findall('.//ss:si', ns):
    t = si.find('.//ss:t', ns)
    if t is not None:
        shared_strings.append(t.text or '')
    else:
        shared_strings.append('')

print(f"Total shared strings: {len(shared_strings)}")
print(f"First 10 strings: {shared_strings[:10]}\n")

# Parse worksheet
rows_data = []
sheet_root = ET.fromstring(sheet_xml)

for row in sheet_root.findall('.//ss:row', ns):
    row_cells = []
    for cell in row.findall('.//ss:c', ns):
        # Get cell value
        t = cell.find('.//ss:v', ns)
        s = cell.find('.//ss:t', ns)
        
        if t is not None:
            # Numeric or reference value
            val = t.text
            # Check if it's a string reference (starts with number)
            if 't' in cell.attrib and cell.attrib['t'] == 's':
                # String reference
                try:
                    idx = int(val)
                    if idx < len(shared_strings):
                        val = shared_strings[idx]
                except:
                    pass
            row_cells.append(val)
        elif s is not None:
            row_cells.append(s.text or '')
        else:
            row_cells.append('')
    
    if row_cells:
        rows_data.append(row_cells)

print(f"Total rows: {len(rows_data)}")
print(f"\nFirst 5 rows:")
for i, row in enumerate(rows_data[:5]):
    print(f"  Row {i}: {row}")

# Create DataFrame
if len(rows_data) > 0:
    headers = rows_data[0]
    data = rows_data[1:]
    
    print(f"\nColumn headers: {headers}")
    print(f"Data rows: {len(data)}")
    
    # Create DataFrame
    df = pd.DataFrame(data, columns=headers)
    
    print(f"\nDataFrame shape: {df.shape}")
    print(f"Columns: {list(df.columns)}")
    
    print(f"\nFirst 5 rows of DataFrame:")
    print(df.head().to_string())
    
    if 'label' in df.columns:
        print(f"\nLabel distribution:")
        print(df['label'].value_counts().to_string())
