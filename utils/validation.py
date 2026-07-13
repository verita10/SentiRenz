"""
Validation module for dataset validation
"""

import math
import pandas as pd
from typing import Tuple, List, Dict


LABEL_ORDER = ['positif', 'negatif', 'netral']
VALID_LABELS = set(LABEL_ORDER)
DEFAULT_TEST_SIZE = 0.2


class DatasetValidationError(Exception):
    """Custom exception for dataset validation errors"""
    pass


def normalize_label_value(label) -> str:
    """Normalize sentiment labels to the official stored format."""
    return str(label).strip().lower()


def normalize_label_column(df: pd.DataFrame, label_column: str) -> pd.DataFrame:
    """Return a DataFrame copy with normalized sentiment labels."""
    normalized_df = df.copy()
    normalized_df[label_column] = normalized_df[label_column].map(
        lambda value: normalize_label_value(value) if pd.notna(value) else value
    )
    return normalized_df


def _get_split_sizes(n_samples: int, test_size=DEFAULT_TEST_SIZE) -> Tuple[int, int]:
    """Calculate train/test row counts for the active classification split."""
    if isinstance(test_size, float):
        n_test = int(math.ceil(n_samples * test_size))
    else:
        n_test = int(test_size)
    return n_samples - n_test, n_test


def validate_training_split_requirements(
    labels: pd.Series,
    test_size=DEFAULT_TEST_SIZE
) -> List[str]:
    """Validate labels for the active stratified train/test split."""
    errors = []
    normalized_labels = labels.dropna().map(normalize_label_value)
    label_counts = normalized_labels.value_counts()
    valid_label_counts = label_counts[label_counts.index.isin(VALID_LABELS)]

    underfilled_labels = [
        label
        for label in LABEL_ORDER
        if valid_label_counts.get(label, 0) < 2
    ]
    if underfilled_labels:
        details = ", ".join(
            f"{label} ({int(valid_label_counts.get(label, 0))} data)"
            for label in underfilled_labels
        )
        errors.append(
            "Each sentiment label needs at least 2 rows for stratified train/test split. "
            f"Insufficient labels: {details}."
        )

    n_classes = len(VALID_LABELS)
    n_train, n_test = _get_split_sizes(len(normalized_labels), test_size)
    if n_test < n_classes:
        errors.append(
            "Dataset is too small for stratified train/test split: "
            f"test set would contain {n_test} rows for {n_classes} labels."
        )
    if n_train < n_classes:
        errors.append(
            "Dataset is too small for stratified train/test split: "
            f"train set would contain {n_train} rows for {n_classes} labels."
        )

    return errors


def validate_dataset(df: pd.DataFrame, text_column: str, label_column: str) -> Tuple[bool, List[str]]:
    """
    Validate dataset for correctness
    
    Checks:
    - DataFrame is not empty
    - Required columns exist
    - Columns are not entirely null
    - No duplicate rows
    - Valid label values
    
    Args:
        df: DataFrame to validate
        text_column: Name of text column
        label_column: Name of label column
        
    Returns:
        Tuple of (is_valid, error_list) where is_valid is bool and error_list contains error messages
    """
    errors = []
    
    # Check if DataFrame is empty
    if df.empty:
        errors.append("Dataset is empty. Please upload a non-empty CSV file.")
        return False, errors
    
    # Check if columns exist
    if text_column not in df.columns:
        errors.append(f"Text column '{text_column}' not found in dataset.")
    
    if label_column not in df.columns:
        errors.append(f"Label column '{label_column}' not found in dataset.")
    
    if errors:
        return False, errors
    
    # Check for empty columns
    text_null_count = df[text_column].isnull().sum()
    label_null_count = df[label_column].isnull().sum()
    
    if text_null_count == len(df):
        errors.append(f"Text column '{text_column}' is entirely empty.")
    elif text_null_count > 0:
        errors.append(f"Text column has {text_null_count} null/missing values.")
    
    if label_null_count == len(df):
        errors.append(f"Label column '{label_column}' is entirely empty.")
    elif label_null_count > 0:
        errors.append(f"Label column has {label_null_count} null/missing values.")
    
    # Check for empty strings in text column
    empty_texts = (df[text_column].astype(str).str.strip() == "").sum()
    if empty_texts > 0:
        errors.append(f"Found {empty_texts} empty or whitespace-only text entries.")
    
    # Check for empty strings in label column
    empty_labels = (df[label_column].astype(str).str.strip() == "").sum()
    if empty_labels > 0:
        errors.append(f"Found {empty_labels} empty or whitespace-only label entries.")
    
    # Check label values
    df_labels = set(df[label_column].dropna().map(normalize_label_value).unique())
    invalid_labels = df_labels - VALID_LABELS
    missing_labels = VALID_LABELS - df_labels
    
    if invalid_labels:
        errors.append(f"Invalid label values found: {', '.join(invalid_labels)}. "
                     f"Valid labels are: positif, negatif, netral")
    
    if missing_labels:
        missing_label_list = [label for label in LABEL_ORDER if label in missing_labels]
        errors.append(
            "Dataset must contain all sentiment labels: positif, negatif, netral. "
            f"Missing labels: {', '.join(missing_label_list)}"
        )
    elif not invalid_labels:
        errors.extend(validate_training_split_requirements(df[label_column]))
    
    return len(errors) == 0, errors


def check_duplicates(df: pd.DataFrame, text_column: str) -> Dict:
    """
    Check for duplicate reviews in text column
    
    Args:
        df: DataFrame to check
        text_column: Name of text column
        
    Returns:
        dict: Information about duplicates
    """
    duplicates_info = {
        'has_duplicates': False,
        'duplicate_count': 0,
        'duplicate_rows': [],
    }
    
    # Check for exact duplicates in text column
    duplicate_mask = df[text_column].duplicated(keep=False)
    duplicate_rows = df[duplicate_mask].index.tolist()
    
    if len(duplicate_rows) > 0:
        duplicates_info['has_duplicates'] = True
        duplicates_info['duplicate_count'] = len(duplicate_rows)
        duplicates_info['duplicate_rows'] = duplicate_rows
    
    return duplicates_info


def get_missing_value_summary(df: pd.DataFrame) -> Dict:
    """
    Get summary of missing/null values in dataset
    
    Args:
        df: DataFrame to analyze
        
    Returns:
        dict: Missing value information
    """
    missing_info = {
        'total_cells': df.size,
        'missing_cells': df.isnull().sum().sum(),
        'missing_percentage': (df.isnull().sum().sum() / df.size) * 100,
        'by_column': {}
    }
    
    for col in df.columns:
        null_count = df[col].isnull().sum()
        if null_count > 0:
            missing_info['by_column'][col] = {
                'null_count': null_count,
                'percentage': (null_count / len(df)) * 100
            }
    
    return missing_info


def get_validation_report(df: pd.DataFrame, text_column: str, label_column: str) -> Dict:
    """
    Get comprehensive validation report for dataset
    
    Args:
        df: DataFrame to validate
        text_column: Name of text column
        label_column: Name of label column
        
    Returns:
        dict: Validation report with all checks
    """
    is_valid, validation_errors = validate_dataset(df, text_column, label_column)
    duplicates = check_duplicates(df, text_column)
    missing_values = get_missing_value_summary(df)
    
    report = {
        'is_valid': is_valid,
        'validation_errors': validation_errors,
        'duplicates': duplicates,
        'missing_values': missing_values,
        'dataset_info': {
            'rows': len(df),
            'columns': len(df.columns),
            'text_column': text_column,
            'label_column': label_column,
        }
    }
    
    return report
