"""
Stopword removal module for Indonesian text processing
"""

from functools import lru_cache
from typing import List, Set

from nltk.corpus import stopwords

from preprocessing.nltk_resources import configure_nltk_data_path

# Custom Indonesian stopwords
CUSTOM_STOPWORDS = {
    'yg',
    'dgn',
    'utk',
    'bgt',
    'banget',
    'kak',
    'bg',
    'dll',
    'jg',
    'juga',
    'udah',
    'sdh',
    'nih',
    'dong',
    'gue',
    'elu',
    'gw',
    'lu',
    'gapapa',
}

# Negation words must be preserved for sentiment analysis.
NEGATION_WORDS = {
    'tidak',
    'tak',
    'bukan',
    'jangan',
    'tanpa',
    'ga',
    'gak',
    'nggak',
    'enggak',
}

# Neutral sentiment cues must be preserved even when NLTK marks them as
# stopwords, because they carry class-specific signal for SentiRenz reviews.
NEUTRAL_SENTIMENT_WORDS = {
    'cukup',
    'lumayan',
    'biasa',
    'standar',
    'sedang',
    'oke',
    'boleh',
    'wajar',
    'normal',
    'terlalu',
    'kurang',
    'lebih',
    'sesuai',
    'pas',
    'netral',
}

@lru_cache(maxsize=1)
def get_nltk_stopwords() -> Set[str]:
    """
    Load NLTK Indonesian stopwords from installed/bundled data.

    Returns:
        Set[str]: Indonesian stopwords from NLTK.
    """
    configure_nltk_data_path()

    try:
        return set(stopwords.words('indonesian'))
    except LookupError as exc:
        raise RuntimeError(
            "NLTK stopwords data tidak ditemukan. "
            "Siapkan data offline dengan: python -m nltk.downloader -d nltk_data stopwords."
        ) from exc

def get_stopwords() -> Set[str]:
    """
    Get combined stopwords (NLTK + custom)
    
    Returns:
        Set[str]: Set of all stopwords
    """
    combined = get_nltk_stopwords().union(CUSTOM_STOPWORDS)
    combined.difference_update(NEGATION_WORDS)
    combined.difference_update(NEUTRAL_SENTIMENT_WORDS)
    return combined

def remove_stopwords(tokens: List[str]) -> List[str]:
    """
    Remove stopwords from token list
    
    Args:
        tokens: List of tokens
        
    Returns:
        List[str]: Tokens with stopwords removed
    """
    if not tokens:
        return []
    
    stopwords_set = get_stopwords()
    
    # Filter out stopwords
    filtered_tokens = [
        token for token in tokens 
        if token.lower() not in stopwords_set
    ]
    
    return filtered_tokens

def get_stopwords_info() -> dict:
    """
    Get information about stopwords
    
    Returns:
        dict: Stopword statistics
    """
    stopwords_set = get_stopwords()
    return {
        'nltk_stopwords': len(get_nltk_stopwords()),
        'custom_stopwords': len(CUSTOM_STOPWORDS),
        'protected_neutral_words': sorted(NEUTRAL_SENTIMENT_WORDS),
        'total_stopwords': len(stopwords_set),
        'custom_list': sorted(CUSTOM_STOPWORDS)
    }

def preprocess_step_4_stopword_removal(tokens: List[str]) -> List[str]:
    """
    Step 4: Stopword removal - Remove common words
    
    Args:
        tokens: List of tokens
        
    Returns:
        List[str]: Tokens with stopwords removed
    """
    return remove_stopwords(tokens)
