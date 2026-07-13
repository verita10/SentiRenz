"""
Warning box component for displaying validation warnings and errors
"""

import tkinter as tk
from ui.styles import colors, fonts


class WarningBox(tk.Frame):
    """Widget for displaying warning/error messages"""
    
    def __init__(self, parent, message: str = "", warning_type: str = "warning", **kwargs):
        """
        Initialize WarningBox
        
        Args:
            parent: Parent widget
            message: Warning/error message
            warning_type: 'warning' (orange), 'error' (red), 'info' (blue), 'success' (green)
            **kwargs: Additional frame arguments
        """
        super().__init__(parent, **kwargs)
        
        # Determine colors based on type
        color_map = {
            'warning': (colors.WARNING_ORANGE, colors.WHITE),
            'error': (colors.ERROR_RED, colors.WHITE),
            'info': (colors.INFO_BLUE, colors.WHITE),
            'success': (colors.SUCCESS_GREEN, colors.WHITE)
        }
        
        bg_color, fg_color = color_map.get(warning_type, color_map['warning'])
        
        self.config(bg=bg_color, relief=tk.FLAT, bd=1)
        
        # Message label
        self.label = tk.Label(
            self,
            text=message,
            font=fonts.get_small_font(),
            bg=bg_color,
            fg=fg_color,
            wraplength=400,
            justify=tk.LEFT
        )
        self.label.pack(padx=10, pady=8, anchor=tk.W, fill=tk.BOTH, expand=True)
    
    def set_message(self, message: str) -> None:
        """Update message text"""
        self.label.config(text=message)
