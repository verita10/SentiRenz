"""
Stemming module for reducing words to their root form using Sastrawi
"""

from Sastrawi.Stemmer.StemmerFactory import StemmerFactory
from typing import List

# Initialize Sastrawi stemmer for Indonesian
stemmer_factory = StemmerFactory()
indonesian_stemmer = stemmer_factory.create_stemmer()


def stem_word(word: str) -> str:
    """
    Reduce word to its root form using Sastrawi
    
    Args:
        word: Input word
        
    Returns:
        str: Stemmed word
    """
    if not word or not isinstance(word, str):
        return ""
    
    return indonesian_stemmer.stem(word)


def stem_tokens(tokens: List[str]) -> List[str]:
    """
    Apply stemming to a list of tokens
    
    Args:
        tokens: List of tokens
        
    Returns:
        List[str]: List of stemmed tokens
    """
    if not tokens:
        return []
    
    stemmed_tokens = [stem_word(token) for token in tokens]
    return stemmed_tokens


def preprocess_step_5_stemming(tokens: List[str]) -> List[str]:
    """
    Step 5: Stemming - Reduce words to root form
    
    Args:
        tokens: List of tokens (should be without stopwords)
        
    Returns:
        List[str]: List of stemmed tokens
    """
    return stem_tokens(tokens)
