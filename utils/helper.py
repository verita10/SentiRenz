"""
Helper module for common utility functions
"""

def create_styled_button(parent, text, command, bg_color, fg_color, font, **kwargs):
    """Create a styled button"""
    import tkinter as tk
    return tk.Button(
        parent,
        text=text,
        command=command,
        bg=bg_color,
        fg=fg_color,
        font=font,
        **kwargs
    )


def create_styled_label(parent, text, font, bg_color, fg_color, **kwargs):
    """Create a styled label"""
    import tkinter as tk
    return tk.Label(
        parent,
        text=text,
        font=font,
        bg=bg_color,
        fg=fg_color,
        **kwargs
    )


def create_styled_frame(parent, bg_color, **kwargs):
    """Create a styled frame"""
    import tkinter as tk
    return tk.Frame(parent, bg=bg_color, **kwargs)
