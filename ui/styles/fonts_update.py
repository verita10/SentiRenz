"""
Add get_tiny_font to fonts module
"""
import tkinter.font as tkFont

SIZE_TINY = 9

def get_tiny_font():
    """Tiny font for footnotes"""
    return tkFont.Font(family="Segoe UI", size=SIZE_TINY)
