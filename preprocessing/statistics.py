"""
Statistics module for calculating preprocessing metrics
"""

from typing import List, Dict
from collections import Counter
import pandas as pd


def calculate_statistics(
    original_text: str,
    cleaned_text: str,
    original_tokens: List[str],
    final_tokens: List[str]
) -> Dict:
    """
    Calculate comprehensive preprocessing statistics
    
    Args:
        original_text: Original text before processing
        cleaned_text: Text after cleaning
        original_tokens: Tokens before stopword removal/stemming
        final_tokens: Final tokens after all processing
        
    Returns:
        dict: Statistics dictionary
    """
    original_length = len(original_text) if original_text else 0
    cleaned_length = len(cleaned_text) if cleaned_text else 0
    
    original_token_count = len(original_tokens) if original_tokens else 0
    final_token_count = len(final_tokens) if final_tokens else 0
    
    # Calculate reductions
    text_reduction = original_length - cleaned_length if original_length > 0 else 0
    text_reduction_percent = (text_reduction / original_length * 100) if original_length > 0 else 0
    
    tokens_removed = original_token_count - final_token_count
    tokens_removed_percent = (tokens_removed / original_token_count * 100) if original_token_count > 0 else 0
    
    stats = {
        'original_text_length': original_length,
        'cleaned_text_length': cleaned_length,
        'text_length_reduction': text_reduction,
        'text_length_reduction_percent': round(text_reduction_percent, 2),
        'original_token_count': original_token_count,
        'final_token_count': final_token_count,
        'tokens_removed': tokens_removed,
        'tokens_removed_percent': round(tokens_removed_percent, 2),
        'final_tokens': final_tokens,
    }
    
    return stats


def get_token_frequency(tokens: List[str]) -> Dict[str, int]:
    """
    Calculate frequency of each token
    
    Args:
        tokens: List of tokens
        
    Returns:
        dict: Token -> count mapping
    """
    if not tokens:
        return {}
    
    counter = Counter(tokens)
    return dict(counter)


def get_top_tokens(tokens: List[str], top_n: int = 20) -> List[tuple]:
    """
    Get most common tokens
    
    Args:
        tokens: List of tokens
        top_n: Number of top tokens to return (default: 20)
        
    Returns:
        List[tuple]: List of (token, count) tuples sorted by count descending
    """
    if not tokens:
        return []
    
    counter = Counter(tokens)
    return counter.most_common(top_n)


def get_statistics_summary(stats: Dict) -> str:
    """
    Generate human-readable statistics summary
    
    Args:
        stats: Statistics dictionary from calculate_statistics()
        
    Returns:
        str: Formatted statistics summary
    """
    summary = (
        f"Original Text Length: {stats['original_text_length']} characters\n"
        f"Cleaned Text Length: {stats['cleaned_text_length']} characters\n"
        f"Text Reduction: {stats['text_length_reduction']} chars ({stats['text_length_reduction_percent']}%)\n\n"
        f"Original Token Count: {stats['original_token_count']}\n"
        f"Final Token Count: {stats['final_token_count']}\n"
        f"Tokens Removed: {stats['tokens_removed']} ({stats['tokens_removed_percent']}%)"
    )
    return summary
