"""
Font definitions for SentiRenz application
"""

import tkinter.font as tkFont

# Font families
FONT_FAMILY_DEFAULT = "Segoe UI"
FONT_FAMILY_MONO = "Courier New"
FONT_FAMILY_SYSTEM = "Arial"

# Font Sizes
SIZE_TITLE = 18
SIZE_SUBTITLE = 14
SIZE_HEADING = 12
SIZE_NORMAL = 11
SIZE_SMALL = 10
SIZE_TINY = 9

# Font Weights
WEIGHT_NORMAL = "normal"
WEIGHT_BOLD = "bold"

# Font Styles
STYLE_NORMAL = "roman"
STYLE_ITALIC = "italic"

# Predefined Font Objects
def get_title_font():
    """Title font - large and bold"""
    return tkFont.Font(family=FONT_FAMILY_DEFAULT, size=SIZE_TITLE, weight=WEIGHT_BOLD)

def get_subtitle_font():
    """Subtitle font - medium and semi-bold"""
    return tkFont.Font(family=FONT_FAMILY_DEFAULT, size=SIZE_SUBTITLE, weight=WEIGHT_BOLD)

def get_heading_font():
    """Heading font"""
    return tkFont.Font(family=FONT_FAMILY_DEFAULT, size=SIZE_HEADING, weight=WEIGHT_BOLD)

def get_normal_font():
    """Normal/regular font"""
    return tkFont.Font(family=FONT_FAMILY_DEFAULT, size=SIZE_NORMAL)

def get_small_font():
    """Small font"""
    return tkFont.Font(family=FONT_FAMILY_DEFAULT, size=SIZE_SMALL)

def get_bold_font():
    """Bold normal font"""
    return tkFont.Font(family=FONT_FAMILY_DEFAULT, size=SIZE_NORMAL, weight=WEIGHT_BOLD)

def get_mono_font():
    """Monospace font for code/data"""
    return tkFont.Font(family=FONT_FAMILY_MONO, size=SIZE_SMALL)

def get_tiny_font():
    """Tiny font for footnotes and small text"""
    return tkFont.Font(family=FONT_FAMILY_DEFAULT, size=SIZE_TINY)
