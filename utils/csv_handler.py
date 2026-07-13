"""
CSV handler module for reading and processing CSV files
"""

import pandas as pd
from pathlib import Path
from typing import Tuple, List, Optional


ZIP_SIGNATURES = (b'PK\x03\x04', b'PK\x05\x06', b'PK\x07\x08')


def _is_zip_or_xlsx_file(file_path: Path) -> bool:
    """Check whether a file starts with a ZIP/XLSX binary signature."""
    with file_path.open('rb') as file:
        header = file.read(4)
    return header.startswith(ZIP_SIGNATURES)


def load_csv(file_path: str) -> pd.DataFrame:
    """
    Load CSV file into pandas DataFrame
    
    Args:
        file_path: Path to CSV file
        
    Returns:
        pd.DataFrame: Loaded dataset
        
    Raises:
        FileNotFoundError: If file does not exist
        Exception: If file cannot be read as CSV
    """
    try:
        file_path = Path(file_path)
        
        if not file_path.exists():
            raise FileNotFoundError(f"File not found: {file_path}")

        if _is_zip_or_xlsx_file(file_path):
            raise ValueError(
                "File appears to be XLSX/ZIP data, not a plain CSV file. "
                "Please export the dataset as CSV before uploading."
            )
        
        # Try to read CSV with common encoding
        try:
            df = pd.read_csv(file_path, encoding='utf-8')
        except UnicodeDecodeError:
            # Try other encodings
            df = pd.read_csv(file_path, encoding='latin-1')
        
        return df
    
    except Exception as e:
        raise Exception(f"Error loading CSV file: {str(e)}")


def detect_text_column(df: pd.DataFrame) -> Optional[str]:
    """
    Detect which column likely contains review text
    
    Heuristics:
    - Column with 'ulasan', 'review', 'teks', 'text', 'comment' in name
    - Column with longest average string length
    - First non-label column
    
    Args:
        df: DataFrame to analyze
        
    Returns:
        str: Name of detected text column, or None if not found
    """
    if df.empty:
        return None
    
    columns = df.columns.tolist()
    
    # Keywords for text/review columns
    text_keywords = ['ulasan', 'review', 'teks', 'text', 'comment', 'komentar', 'catatan']
    label_keywords = ['label', 'sentimen', 'sentiment', 'target', 'kelas', 'class']
    
    # Search by keyword
    for col in columns:
        col_lower = col.lower()
        if any(keyword in col_lower for keyword in text_keywords):
            return col
    
    # Find column with longest average string length (likely text column)
    text_lengths = {}
    for col in columns:
        # Skip obvious label columns
        if any(keyword in col.lower() for keyword in label_keywords):
            continue
        
        if df[col].dtype == 'object':
            try:
                avg_length = df[col].astype(str).str.len().mean()
                text_lengths[col] = avg_length
            except:
                pass
    
    if text_lengths:
        return max(text_lengths, key=text_lengths.get)
    
    # Return first non-label column
    for col in columns:
        if not any(keyword in col.lower() for keyword in label_keywords):
            return col
    
    return None


def detect_label_column(df: pd.DataFrame) -> Optional[str]:
    """
    Detect which column contains sentiment labels
    
    Heuristics:
    - Column with 'label', 'sentimen', 'sentiment', 'target' in name
    - Column with few unique values (typically 3-5 for sentiment)
    
    Args:
        df: DataFrame to analyze
        
    Returns:
        str: Name of detected label column, or None if not found
    """
    if df.empty:
        return None
    
    columns = df.columns.tolist()
    label_keywords = ['label', 'sentimen', 'sentiment', 'target', 'kelas', 'class']
    
    # Search by keyword
    for col in columns:
        col_lower = col.lower()
        if any(keyword in col_lower for keyword in label_keywords):
            return col
    
    # Find column with few unique values (likely label)
    candidates = []
    for col in columns:
        unique_count = df[col].nunique()
        if 2 <= unique_count <= 10:  # Typical for labels
            candidates.append((col, unique_count))
    
    if candidates:
        # Return column with fewest unique values
        return min(candidates, key=lambda x: x[1])[0]
    
    return None


def get_column_suggestions(df: pd.DataFrame) -> Tuple[List[str], Optional[str], Optional[str]]:
    """
    Get column names and suggestions for text and label columns
    
    Args:
        df: DataFrame to analyze
        
    Returns:
        Tuple of (all_columns, suggested_text_col, suggested_label_col)
    """
    if df.empty:
        return [], None, None
    
    columns = df.columns.tolist()
    text_col = detect_text_column(df)
    label_col = detect_label_column(df)
    
    return columns, text_col, label_col


def get_dataset_info(df: pd.DataFrame, text_col: str, label_col: str) -> dict:
    """
    Get basic information about dataset
    
    Args:
        df: DataFrame
        text_col: Name of text column
        label_col: Name of label column
        
    Returns:
        dict: Dataset information
    """
    info = {
        'total_rows': len(df),
        'total_columns': len(df.columns),
        'text_column': text_col,
        'label_column': label_col,
        'columns': df.columns.tolist(),
        'null_count_text': df[text_col].isnull().sum(),
        'null_count_label': df[label_col].isnull().sum(),
        'unique_labels': df[label_col].nunique(),
        'label_distribution': df[label_col].value_counts().to_dict(),
    }
    return info


def preview_dataset(df: pd.DataFrame, text_col: str, label_col: str, rows: int = 5) -> pd.DataFrame:
    """
    Get preview of dataset with specific columns
    
    Args:
        df: DataFrame
        text_col: Name of text column
        label_col: Name of label column
        rows: Number of rows to preview
        
    Returns:
        pd.DataFrame: Preview subset
    """
    return df[[text_col, label_col]].head(rows)
