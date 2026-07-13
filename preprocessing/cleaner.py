"""
Text cleaning module for removing unwanted characters and normalizing text
"""

import re
from typing import Optional

# Try to import emoji module, but don't fail if it's not available
try:
    import emoji
    HAS_EMOJI = True
except ImportError:
    HAS_EMOJI = False


def case_folding(text: str) -> str:
    """
    Convert text to lowercase
    
    Args:
        text: Input text
        
    Returns:
        str: Lowercased text
    """
    return text.lower()


def remove_urls(text: str) -> str:
    """
    Remove URLs from text
    
    Args:
        text: Input text
        
    Returns:
        str: Text without URLs
    """
    # Remove http/https URLs
    text = re.sub(r'http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F][0-9a-fA-F]))+', '', text)
    # Remove www URLs
    text = re.sub(r'www\.[a-zA-Z0-9-]+\.[a-zA-Z]+', '', text)
    return text


def remove_mentions(text: str) -> str:
    """
    Remove @mentions from text
    
    Args:
        text: Input text
        
    Returns:
        str: Text without mentions
    """
    return re.sub(r'@\w+', '', text)


def remove_hashtags(text: str) -> str:
    """
    Remove #hashtags from text
    
    Args:
        text: Input text
        
    Returns:
        str: Text without hashtags
    """
    return re.sub(r'#\w+', '', text)


def remove_numbers(text: str) -> str:
    """
    Remove numbers from text
    
    Args:
        text: Input text
        
    Returns:
        str: Text without numbers
    """
    return re.sub(r'\d+', '', text)


def remove_emojis(text: str) -> str:
    """
    Remove emojis from text
    
    Args:
        text: Input text
        
    Returns:
        str: Text without emojis
    """
    if HAS_EMOJI:
        return emoji.replace_emoji(text, replace='')
    else:
        # Fallback: remove common emoji Unicode ranges
        # Remove emoji and other symbols
        return re.sub(r'[\U0001F300-\U0001F9FF]|[\U0001F600-\U0001F64F]|[\U0001F1E0-\U0001F1FF]', '', text)


def remove_extra_spaces(text: str) -> str:
    """
    Remove extra spaces and normalize whitespace
    
    Args:
        text: Input text
        
    Returns:
        str: Text with normalized spaces
    """
    # Replace multiple spaces with single space
    text = re.sub(r'\s+', ' ', text)
    # Strip leading/trailing whitespace
    return text.strip()


def remove_punctuation(text: str) -> str:
    """
    Remove punctuation marks from text
    
    Args:
        text: Input text
        
    Returns:
        str: Text without punctuation
    """
    # Keep only letters, numbers, and spaces
    return re.sub(r'[^\w\s]', '', text)


def clean_text(text: str) -> str:
    """
    Complete text cleaning pipeline
    
    Removes:
    - URLs
    - Mentions
    - Hashtags
    - Numbers
    - Emojis
    - Punctuation
    - Extra spaces
    
    Args:
        text: Input text
        
    Returns:
        str: Cleaned text
    """
    if not isinstance(text, str) or not text.strip():
        return ""
    
    # Apply cleaning steps
    text = remove_urls(text)
    text = remove_mentions(text)
    text = remove_hashtags(text)
    text = remove_numbers(text)
    text = remove_emojis(text)
    text = remove_punctuation(text)
    text = remove_extra_spaces(text)
    
    return text


def preprocess_step_1_case_folding(text: str) -> str:
    """
    Step 1: Case folding - Convert to lowercase
    
    Args:
        text: Input text
        
    Returns:
        str: Lowercased text
    """
    return case_folding(text)


def preprocess_step_2_cleaning(text: str) -> str:
    """
    Step 2: Text cleaning - Remove special chars
    
    Args:
        text: Input text
        
    Returns:
        str: Cleaned text
    """
    return clean_text(text)
