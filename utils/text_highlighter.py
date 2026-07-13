"""
Text Highlighter - Highlight keywords in text for search results
"""

import re
from typing import List, Tuple


class TextHighlighter:
    """
    Utility for highlighting keywords in text.
    Supports case-insensitive matching and special character handling.
    """
    
    @staticmethod
    def highlight_keywords(text: str, keywords: List[str], 
                          open_tag: str = "<mark>", 
                          close_tag: str = "</mark>") -> str:
        """
        Highlight keywords in text with HTML tags.
        
        Args:
            text: Text to highlight
            keywords: List of keywords to highlight
            open_tag: Opening tag (default: <mark>)
            close_tag: Closing tag (default: </mark>)
            
        Returns:
            Text with highlighted keywords
        """
        if not keywords or not text:
            return text
        
        # Clean and sort keywords by length (longest first) to avoid nested replacements
        keywords = [k.strip() for k in keywords if k.strip()]
        keywords = sorted(set(keywords), key=len, reverse=True)
        
        result = text
        for keyword in keywords:
            # Case-insensitive regex pattern with word boundaries
            pattern = r'\b' + re.escape(keyword) + r'\b'
            replacement = f"{open_tag}{keyword}{close_tag}"
            result = re.sub(pattern, replacement, result, flags=re.IGNORECASE)
        
        return result
    
    @staticmethod
    def highlight_in_display(text: str, keywords: List[str], 
                            max_length: int = 150) -> str:
        """
        Highlight keywords and truncate text for display.
        Tries to keep keyword in context.
        
        Args:
            text: Text to display
            keywords: Keywords to highlight
            max_length: Maximum length of displayed text
            
        Returns:
            Highlighted and truncated text
        """
        if not text:
            return ""
        
        # Find first keyword position to center display around it
        start_pos = 0
        if keywords:
            keywords_lower = [k.lower() for k in keywords if k.strip()]
            text_lower = text.lower()
            
            for keyword in keywords_lower:
                pos = text_lower.find(keyword)
                if pos != -1:
                    # Center around keyword
                    start_pos = max(0, pos - max_length // 3)
                    break
        
        # Truncate with ellipsis
        if len(text) > max_length:
            if start_pos > 0:
                display_text = "..." + text[start_pos:start_pos + max_length]
            else:
                display_text = text[:max_length] + "..."
        else:
            display_text = text
        
        # Highlight keywords
        return TextHighlighter.highlight_keywords(display_text, keywords or [])
    
    @staticmethod
    def extract_highlights(text: str, keywords: List[str]) -> List[Tuple[str, int, int]]:
        """
        Extract highlighted positions and context.
        
        Args:
            text: Text to analyze
            keywords: Keywords to find
            
        Returns:
            List of (matched_text, start_pos, end_pos) tuples
        """
        highlights = []
        if not keywords or not text:
            return highlights
        
        text_lower = text.lower()
        keywords = [k.strip().lower() for k in keywords if k.strip()]
        
        for keyword in keywords:
            # Find all occurrences
            start = 0
            while True:
                pos = text_lower.find(keyword, start)
                if pos == -1:
                    break
                
                end = pos + len(keyword)
                highlights.append((text[pos:end], pos, end))
                start = end
        
        # Sort by position and remove duplicates
        highlights = sorted(set(highlights), key=lambda x: x[1])
        return highlights
    
    @staticmethod
    def get_context_snippet(text: str, keyword: str, context_length: int = 50) -> str:
        """
        Get a snippet of text with context around a keyword.
        
        Args:
            text: Full text
            keyword: Keyword to get context for
            context_length: Characters before and after keyword
            
        Returns:
            Context snippet with "..." if truncated
        """
        if not text or not keyword:
            return ""
        
        text_lower = text.lower()
        keyword_lower = keyword.lower()
        
        pos = text_lower.find(keyword_lower)
        if pos == -1:
            return ""
        
        start = max(0, pos - context_length)
        end = min(len(text), pos + len(keyword) + context_length)
        
        snippet = text[start:end]
        if start > 0:
            snippet = "..." + snippet
        if end < len(text):
            snippet = snippet + "..."
        
        return snippet
    
    @staticmethod
    def count_matches(text: str, keyword: str) -> int:
        """
        Count occurrences of keyword in text (case-insensitive).
        
        Args:
            text: Text to search
            keyword: Keyword to count
            
        Returns:
            Number of matches
        """
        if not text or not keyword:
            return 0
        
        pattern = r'\b' + re.escape(keyword.strip()) + r'\b'
        matches = re.findall(pattern, text, flags=re.IGNORECASE)
        return len(matches)
    
    @staticmethod
    def prepare_for_display(text: str, max_length: int = 200) -> str:
        """
        Clean and prepare text for display in UI.
        
        Args:
            text: Text to prepare
            max_length: Maximum length
            
        Returns:
            Cleaned text
        """
        if not text:
            return ""
        
        # Remove extra whitespace
        text = ' '.join(text.split())
        
        # Truncate if needed
        if len(text) > max_length:
            text = text[:max_length] + "..."
        
        return text
