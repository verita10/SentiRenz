"""
Sidebar navigation component
"""

import tkinter as tk
from tkinter import ttk
from typing import Callable, Dict, Optional
from ui.styles import colors, fonts
from config import strings_id as strings


class Sidebar(tk.Frame):
    """Sidebar navigation component with page switching"""
    
    def __init__(self, parent, page_switch_callback: Callable[[str], None], **kwargs):
        """
        Initialize sidebar
        
        Args:
            parent: Parent widget
            page_switch_callback: Callback function when page is clicked
        """
        super().__init__(parent, **kwargs)
        
        self.page_switch_callback = page_switch_callback
        self.current_page = None
        self.nav_buttons: Dict[str, tk.Button] = {}
        
        # Configure sidebar
        self.configure(bg=colors.SIDEBAR_BG, width=250)
        self.pack_propagate(False)
        
        self._create_header()
        self._create_navigation()
        self._create_footer()
    
    def _create_header(self) -> None:
        """Create header section with app name"""
        header_frame = tk.Frame(self, bg=colors.SIDEBAR_BG)
        header_frame.pack(fill=tk.X, padx=15, pady=20)
        
        # App title
        title = tk.Label(
            header_frame,
            text="SentiRenz",
            font=fonts.get_subtitle_font(),
            bg=colors.SIDEBAR_BG,
            fg=colors.SIDEBAR_TEXT
        )
        title.pack(anchor=tk.W)
        
        # Subtitle
        subtitle = tk.Label(
            header_frame,
            text=strings.DASHBOARD_DESC,
            font=fonts.get_small_font(),
            bg=colors.SIDEBAR_BG,
            fg=colors.GRAY_LIGHT
        )
        subtitle.pack(anchor=tk.W)
        
        # Separator
        separator = ttk.Separator(self, orient=tk.HORIZONTAL)
        separator.pack(fill=tk.X, padx=10, pady=10)
    
    def _create_navigation(self) -> None:
        """Create navigation buttons"""
        nav_frame = tk.Frame(self, bg=colors.SIDEBAR_BG)
        nav_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Page list
        pages = [
            (strings.NAV_DASHBOARD, "dashboard", "🏠"),
            (strings.NAV_UPLOAD, "upload", "📤"),
            (strings.PREPROCESSING_TITLE, "preprocessing", "⚙️"),
            (strings.CLASSIFICATION_TITLE, "classification", "🤖"),
            (strings.EVALUATION_TITLE, "evaluation", "📊"),
            (strings.SEARCH_TITLE, "search", "🔍"),
            (strings.NAV_WORDCLOUD, "wordcloud", "☁️"),
        ]
        
        for page_name, page_id, icon in pages:
            btn = self._create_nav_button(nav_frame, page_name, page_id, icon)
            self.nav_buttons[page_id] = btn
    
    def _create_nav_button(self, parent: tk.Frame, label: str, page_id: str, icon: str) -> tk.Button:
        """
        Create a navigation button
        
        Args:
            parent: Parent frame
            label: Button label
            page_id: Page identifier
            icon: Icon emoji
            
        Returns:
            Created button widget
        """
        def on_click():
            self.set_active_page(page_id)
            self.page_switch_callback(page_id)
        
        btn = tk.Button(
            parent,
            text=f"{icon} {label}",
            command=on_click,
            bg=colors.SIDEBAR_BG,
            fg=colors.SIDEBAR_TEXT,
            font=fonts.get_normal_font(),
            border=0,
            padx=15,
            pady=12,
            justify=tk.LEFT,
            anchor=tk.W,
            activebackground=colors.SIDEBAR_HOVER,
            activeforeground=colors.SIDEBAR_TEXT,
            cursor="hand2"
        )
        btn.pack(fill=tk.X, pady=5)
        
        return btn
    
    def set_active_page(self, page_id: str) -> None:
        """
        Set active page styling
        
        Args:
            page_id: Page identifier
        """
        # Reset previous active button
        if self.current_page and self.current_page in self.nav_buttons:
            self.nav_buttons[self.current_page].configure(
                bg=colors.SIDEBAR_BG,
                fg=colors.SIDEBAR_TEXT
            )
        
        # Set new active button
        if page_id in self.nav_buttons:
            self.nav_buttons[page_id].configure(
                bg=colors.ACCENT_PINK,
                fg=colors.BLACK
            )
            self.current_page = page_id
    
    def _create_footer(self) -> None:
        """Create footer section"""
        footer_frame = tk.Frame(self, bg=colors.SIDEBAR_BG)
        footer_frame.pack(fill=tk.X, side=tk.BOTTOM, padx=15, pady=15)
        
        # Separator
        separator = ttk.Separator(self, orient=tk.HORIZONTAL)
        separator.pack(fill=tk.X, padx=10, pady=10)
        
        # Company info
        company = tk.Label(
            footer_frame,
            text="Renz BeautyCare",
            font=fonts.get_small_font(),
            bg=colors.SIDEBAR_BG,
            fg=colors.SIDEBAR_TEXT,
            wraplength=220,
            justify=tk.LEFT
        )
        company.pack(anchor=tk.W, pady=5)
        
        # Version
        version = tk.Label(
            footer_frame,
            text="v1.0.0",
            font=fonts.get_tiny_font(),
            bg=colors.SIDEBAR_BG,
            fg=colors.GRAY_LIGHT
        )
        version.pack(anchor=tk.W)
