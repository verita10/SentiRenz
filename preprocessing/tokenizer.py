"""
Tokenization module for splitting text into words
"""

from typing import List

from nltk.tokenize import TreebankWordTokenizer


_TOKENIZER = TreebankWordTokenizer()

def tokenize(text: str) -> List[str]:
    """
    Tokenize text into words using NLTK TreebankWordTokenizer
    
    Args:
        text: Input text
        
    Returns:
        List[str]: List of tokens (words)
    """
    if not text or not isinstance(text, str):
        return []
    
    tokens = _TOKENIZER.tokenize(text)
    return tokens

def preprocess_step_3_tokenization(text: str) -> List[str]:
    """
    Step 3: Tokenization - Split text into words
    
    Args:
        text: Input text (should be cleaned)
        
    Returns:
        List[str]: List of tokens
    """
    return tokenize(text)
