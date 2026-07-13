"""
Main application window for SentiRenz
"""

import tkinter as tk
from tkinter import ttk
from typing import Dict, Type
from ui.styles import colors, fonts
from ui.components.sidebar import Sidebar
from core.state_manager import state_manager
from config.constants import (
    WINDOW_WIDTH, WINDOW_HEIGHT, WINDOW_MIN_WIDTH, WINDOW_MIN_HEIGHT,
    APP_NAME, APP_VERSION
)
from config import strings_id as strings
from utils.resource_path import resource_path


class MainWindow(tk.Tk):
    """Main application window with dynamic page switching"""
    
    def __init__(self):
        super().__init__()
        
        # Configure window
        self.title(f"{APP_NAME} v{APP_VERSION}")
        self.geometry(f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
        self.minsize(WINDOW_MIN_WIDTH, WINDOW_MIN_HEIGHT)
        
        # Configure window appearance
        self.configure(bg=colors.BG_MAIN)
        
        # Set window icon when bundled/source asset is available.
        icon_path = resource_path("assets", "logo", "icon.ico")
        if icon_path.exists():
            try:
                self.iconbitmap(str(icon_path))
            except tk.TclError:
                pass
        
        # Center window on screen
        self._center_window()
        
        # Pages dictionary
        self.pages: Dict[str, tk.Frame] = {}
        self.current_page_name = None
        
        # Create main layout
        self._create_layout()
        
        # Bind resize event
        self.bind("<Configure>", self._on_window_resize)
    
    def _center_window(self) -> None:
        """Center window on screen"""
        self.update_idletasks()
        
        # Get screen dimensions
        screen_width = self.winfo_screenwidth()
        screen_height = self.winfo_screenheight()
        
        # Calculate position
        x = (screen_width - WINDOW_WIDTH) // 2
        y = (screen_height - WINDOW_HEIGHT) // 2
        
        self.geometry(f"+{x}+{y}")
    
    def _create_layout(self) -> None:
        """Create main layout with sidebar and content area"""
        # Main container
        main_container = tk.Frame(self, bg=colors.BG_MAIN)
        main_container.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
        main_container.grid_rowconfigure(0, weight=1)
        main_container.grid_columnconfigure(1, weight=1)
        
        # Create sidebar
        self.sidebar = Sidebar(main_container, self.switch_page, bg=colors.SIDEBAR_BG)
        self.sidebar.grid(row=0, column=0, sticky="nsew")
        
        # Create content area frame
        content_frame = tk.Frame(main_container, bg=colors.BG_MAIN)
        content_frame.grid(row=0, column=1, sticky="nsew", padx=0, pady=0)
        content_frame.grid_rowconfigure(1, weight=1)
        content_frame.grid_columnconfigure(0, weight=1)
        
        # Header frame
        self.header_frame = tk.Frame(content_frame, bg=colors.WHITE, height=70)
        self.header_frame.pack(fill=tk.X, side=tk.TOP)
        self.header_frame.pack_propagate(False)
        
        # Page title in header
        self.page_title = tk.Label(
            self.header_frame,
            text=strings.DASHBOARD_TITLE,
            font=fonts.get_title_font(),
            bg=colors.WHITE,
            fg=colors.TEXT_PRIMARY,
            anchor=tk.W
        )
        self.page_title.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)
        
        # Header separator
        separator = ttk.Separator(content_frame, orient=tk.HORIZONTAL)
        separator.pack(fill=tk.X)
        
        # Pages container
        self.pages_container = tk.Frame(content_frame, bg=colors.BG_MAIN)
        self.pages_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        self.pages_container.grid_rowconfigure(0, weight=1)
        self.pages_container.grid_columnconfigure(0, weight=1)
        
        # Import and register pages
        self._register_pages()
    
    def _register_pages(self) -> None:
        """Register all pages"""
        from ui.pages.dashboard_page import DashboardPage
        from ui.pages.upload_page import UploadPage
        from ui.pages.preprocessing_page import PreprocessingPage
        from ui.pages.classification_page import ClassificationPage
        from ui.pages.evaluation_page import EvaluationPage
        from ui.pages.search_page import SearchPage
        from ui.pages.wordcloud_page import WordcloudPage
        
        page_classes = {
            "dashboard": DashboardPage,
            "upload": UploadPage,
            "preprocessing": PreprocessingPage,
            "classification": ClassificationPage,
            "evaluation": EvaluationPage,
            "search": SearchPage,
            "wordcloud": WordcloudPage,
        }
        
        for page_name, page_class in page_classes.items():
            frame = page_class(self.pages_container)
            frame.grid(row=0, column=0, sticky="nsew")
            self.pages[page_name] = frame
        
        # Show dashboard by default
        self.switch_page("dashboard")
    
    def switch_page(self, page_name: str) -> None:
        """
        Switch to a different page
        
        Args:
            page_name: Name of the page to switch to
        """
        if page_name not in self.pages:
            return
        
        # Show new page (bring to front of stacking order)
        self.current_page_name = page_name
        self.pages[page_name].tkraise()
        
        # Update header
        page_titles = {
            "dashboard": strings.DASHBOARD_TITLE,
            "upload": strings.UPLOAD_TITLE,
            "preprocessing": strings.PREPROCESSING_TITLE,
            "classification": strings.CLASSIFICATION_TITLE,
            "evaluation": strings.EVALUATION_TITLE,
            "search": strings.SEARCH_TITLE,
            "wordcloud": strings.WORDCLOUD_TITLE,
        }
        
        self.page_title.config(text=page_titles.get(page_name, "Page"))
        
        # Update sidebar active button
        self.sidebar.set_active_page(page_name)
        
        # Update state
        state_manager.set_state("current_page", page_name)
        
        # Refresh the page to update state-dependent UI elements
        if hasattr(self.pages[page_name], 'update_page'):
            try:
                self.pages[page_name].update_page()
            except Exception as e:
                print(f"Error updating page {page_name}: {e}")
        elif hasattr(self.pages[page_name], 'refresh'):
            try:
                self.pages[page_name].refresh()
            except Exception as e:
                print(f"Error refreshing page {page_name}: {e}")
    
    def _on_window_resize(self, event=None) -> None:
        """Handle window resize events"""
        # Can add responsive layout logic here if needed
        pass
    
    def run(self) -> None:
        """Start the application"""
        self.mainloop()
