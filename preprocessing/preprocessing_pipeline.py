"""
Preprocessing pipeline combining all preprocessing steps
"""

from typing import Dict, List, Tuple
import pandas as pd

from preprocessing.cleaner import (
    preprocess_step_1_case_folding,
    preprocess_step_2_cleaning
)
from preprocessing.tokenizer import preprocess_step_3_tokenization
from preprocessing.stopword_handler import preprocess_step_4_stopword_removal
from preprocessing.stemmer import preprocess_step_5_stemming
from preprocessing.statistics import (
    calculate_statistics,
    get_token_frequency,
    get_top_tokens,
    get_statistics_summary
)


def preprocess_text(text: str) -> Dict:
    """
    Complete preprocessing pipeline for a single text
    
    Steps:
    1. Case folding - Convert to lowercase
    2. Cleaning - Remove URLs, mentions, hashtags, numbers, emojis, punctuation
    3. Tokenization - Split into words
    4. Stopword removal - Remove common words
    5. Stemming - Reduce to root form
    
    Args:
        text: Input text to preprocess
        
    Returns:
        dict: Detailed preprocessing result with all intermediate steps
    """
    original_text = text
    
    # Step 1: Case folding
    step1_result = preprocess_step_1_case_folding(text)
    
    # Step 2: Cleaning
    step2_result = preprocess_step_2_cleaning(step1_result)
    
    # Step 3: Tokenization
    step3_result = preprocess_step_3_tokenization(step2_result)
    
    # Step 4: Stopword removal
    step4_result = preprocess_step_4_stopword_removal(step3_result)
    
    # Step 5: Stemming
    step5_result = preprocess_step_5_stemming(step4_result)
    
    # Calculate statistics
    stats = calculate_statistics(
        original_text,
        step2_result,
        step3_result,
        step5_result
    )
    
    result = {
        'original_text': original_text,
        'step1_case_folding': step1_result,
        'step2_cleaning': step2_result,
        'step3_tokenization': step3_result,
        'step4_stopword_removal': step4_result,
        'step5_stemming': step5_result,
        'final_text': ' '.join(step5_result),
        'final_tokens': step5_result,
        'statistics': stats,
    }
    
    return result


def preprocess_dataframe(
    df: pd.DataFrame,
    text_column: str
) -> Tuple[pd.DataFrame, Dict]:
    """
    Preprocess entire DataFrame column
    
    Args:
        df: Input DataFrame
        text_column: Name of column containing text to preprocess
        
    Returns:
        Tuple of (processed_dataframe, preprocessing_stats)
    """
    if df.empty or text_column not in df.columns:
        raise ValueError(f"Column '{text_column}' not found in DataFrame")
    
    # Preprocess each text
    preprocessed_results = []
    all_final_tokens = []
    failed_rows = []  # ML-003 FIX: Track failed rows

    for idx, text in enumerate(df[text_column]):
        try:
            result = preprocess_text(str(text))
            preprocessed_results.append(result)
            all_final_tokens.extend(result['final_tokens'])
        except Exception as e:
            # ML-003 FIX: Track failed rows, jangan cuma print
            print(f"Error preprocessing row {idx}: {str(e)}")
            failed_rows.append({'index': idx, 'text': text, 'error': str(e)})
            preprocessed_results.append({
                'original_text': text,
                'final_text': None,  # ML-003 FIX: None instead of '' to mark as failed
                'final_tokens': None,  # ML-003 FIX: None instead of []
                'statistics': {
                    'original_text_length': 0,
                    'final_token_count': 0,
                    'tokens_removed': 0,
                },
                '_preprocessing_error': str(e),  # ML-003 FIX: Track error explicitly
            })

    # ML-003 FIX: Raise error jika ada rows yang gagal preprocessing
    if failed_rows:
        error_summary = f"{len(failed_rows)} rows failed preprocessing (out of {len(df)} total)"
        # Print failed rows for debugging
        for row in failed_rows[:5]:  # Show first 5
            print(f"  Row {row['index']}: {row['error']}")
        if len(failed_rows) > 5:
            print(f"  ... and {len(failed_rows) - 5} more failures")
        raise ValueError(error_summary)
    
    # Create processed DataFrame
    processed_df = df.copy()
    processed_df['preprocessed_text'] = [r['final_text'] for r in preprocessed_results]
    processed_df['tokens'] = [r['final_tokens'] for r in preprocessed_results]

    # ML-003 FIX: Statistics calculation handles failed rows gracefully
    # Only calculate for successful rows
    successful_results = [r for r in preprocessed_results if r['final_text'] is not None]

    if successful_results:
        total_original_chars = sum(r['statistics']['original_text_length'] for r in successful_results)
        total_final_tokens = sum(r['statistics']['final_token_count'] for r in successful_results)
        total_tokens_removed = sum(r['statistics']['tokens_removed'] for r in successful_results)
        successful_count = len(successful_results)
    else:
        total_original_chars = 0
        total_final_tokens = 0
        total_tokens_removed = 0
        successful_count = 0

    preprocessing_stats = {
        'total_rows_processed': len(preprocessed_results),
        'successful_rows': successful_count,
        'failed_rows': len(failed_rows),  # ML-003 FIX: Track failed count
        'total_original_characters': total_original_chars,
        'total_final_tokens': total_final_tokens,
        'total_tokens_removed': total_tokens_removed,
        'average_tokens_per_row': round(total_final_tokens / successful_count, 2) if successful_count else 0,
        'token_frequency': get_token_frequency(all_final_tokens),
        'top_20_tokens': get_top_tokens(all_final_tokens, 20),
        'unique_tokens': len(set(all_final_tokens)),
        'failed_row_indices': [r['index'] for r in failed_rows],  # ML-003 FIX: Track which rows failed
    }
    
    return processed_df, preprocessing_stats


def preprocess_pipeline(df: pd.DataFrame, text_column: str) -> Dict:
    """
    Main preprocessing pipeline interface
    
    Args:
        df: Input DataFrame
        text_column: Name of text column to preprocess
        
    Returns:
        dict: Complete preprocessing results including processed DataFrame
    """
    try:
        processed_df, stats = preprocess_dataframe(df, text_column)
        
        return {
            'success': True,
            'processed_dataframe': processed_df,
            'statistics': stats,
            'error': None
        }
    
    except Exception as e:
        return {
            'success': False,
            'processed_dataframe': None,
            'statistics': None,
            'error': str(e)
        }
