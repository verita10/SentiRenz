"""
Wordcloud Page - Text visualization using wordcloud
"""

import tkinter as tk
from tkinter import messagebox, ttk
import threading
import pandas as pd
from PIL import Image, ImageTk
import io

from ui.styles import colors, fonts
from ui.components.scrollable_frame import ScrollableFrame
from core.state_manager import StateManager
from visualization.wordcloud_generator import WordCloudGenerator
from config import strings_id as strings


class WordcloudPage(tk.Frame):
    """Page for wordcloud visualization"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg=colors.BG_MAIN, **kwargs)
        self.state_manager = StateManager()
        self.wordcloud_generator = WordCloudGenerator(width=1000, height=700)
        self.current_wordcloud = None
        self.current_image_tk = None
        self.wordcloud_image_label = None
        self.processing_thread = None
        
        self._create_widgets()
    
    def _create_widgets(self) -> None:
        """Create wordcloud page widgets"""
        # Main container with scrollable area
        scroll_container = ScrollableFrame(self, bg=colors.BG_MAIN)
        scroll_container.pack(fill=tk.BOTH, expand=True)
        
        main_container = scroll_container.get_inner_frame()
        
        # Title section
        title_frame = tk.Frame(main_container, bg=colors.BG_MAIN)
        title_frame.pack(fill=tk.X, pady=(0, 15))
        
        title = tk.Label(
            title_frame,
            text=strings.WORDCLOUD_TITLE,
            font=fonts.get_heading_font(),
            bg=colors.BG_MAIN,
            fg=colors.TEXT_PRIMARY
        )
        title.pack(anchor=tk.W)
        
        description = tk.Label(
            title_frame,
            text=strings.WORDCLOUD_DESC,
            font=fonts.get_normal_font(),
            bg=colors.BG_MAIN,
            fg=colors.TEXT_SECONDARY
        )
        description.pack(anchor=tk.W, pady=(5, 0))
        
        # Control section
        control_frame = tk.Frame(main_container, bg=colors.WHITE, relief=tk.RAISED, bd=1)
        control_frame.pack(fill=tk.X, pady=(0, 15))
        
        # Sentiment filter
        filter_label = tk.Label(
            control_frame,
            text=strings.WORDCLOUD_SENTIMENT_FILTER,
            font=fonts.get_bold_font(),
            bg=colors.WHITE,
            fg=colors.TEXT_PRIMARY
        )
        filter_label.pack(anchor=tk.W, padx=15, pady=(10, 5))
        
        filter_frame = tk.Frame(control_frame, bg=colors.WHITE)
        filter_frame.pack(fill=tk.X, padx=15, pady=(0, 10))
        
        self.sentiment_var = tk.StringVar(value="semua")
        
        sentiments = [
            (strings.WORDCLOUD_ALL_SENTIMENTS, "semua"),
            (strings.WORDCLOUD_POSITIVE, "positif"),
            (strings.WORDCLOUD_NEGATIVE, "negatif"),
            (strings.WORDCLOUD_NEUTRAL, "netral"),
        ]
        
        for label, value in sentiments:
            rb = tk.Radiobutton(
                filter_frame,
                text=label,
                variable=self.sentiment_var,
                value=value,
                bg=colors.WHITE,
                fg=colors.TEXT_PRIMARY,
                font=fonts.get_normal_font(),
                activebackground=colors.WHITE,
                activeforeground=colors.ACCENT_PINK,
                selectcolor=colors.WHITE
            )
            rb.pack(side=tk.LEFT, padx=10)
        
        # Colormap selection
        colormap_label = tk.Label(
            control_frame,
            text=strings.WORDCLOUD_COLORMAP,
            font=fonts.get_bold_font(),
            bg=colors.WHITE,
            fg=colors.TEXT_PRIMARY
        )
        colormap_label.pack(anchor=tk.W, padx=15, pady=(10, 5))
        
        colormap_frame = tk.Frame(control_frame, bg=colors.WHITE)
        colormap_frame.pack(fill=tk.X, padx=15, pady=(0, 10))
        
        tk.Label(
            colormap_frame,
            text="Pilih skema warna:",
            bg=colors.WHITE,
            fg=colors.TEXT_SECONDARY,
            font=fonts.get_small_font()
        ).pack(side=tk.LEFT, padx=(0, 10))
        
        self.colormap_var = tk.StringVar(value="viridis")
        colormap_options = ["viridis", "plasma", "inferno", "magma", "cividis", "twilight", "rainbow"]
        
        self.colormap_combo = ttk.Combobox(
            colormap_frame,
            textvariable=self.colormap_var,
            values=colormap_options,
            state="readonly",
            width=15
        )
        self.colormap_combo.pack(side=tk.LEFT)
        
        # Buttons
        button_frame = tk.Frame(control_frame, bg=colors.WHITE)
        button_frame.pack(fill=tk.X, padx=15, pady=(0, 10))
        
        self.generate_btn = tk.Button(
            button_frame,
            text=strings.WORDCLOUD_GENERATE_BUTTON,
            command=self._generate_wordcloud,
            bg=colors.ACCENT_PINK,
            fg=colors.WHITE,
            font=fonts.get_bold_font(),
            padx=20,
            pady=8,
            relief=tk.RAISED,
            cursor="hand2",
            activebackground=colors.ACCENT_PINK_DARK
        )
        self.generate_btn.pack(side=tk.LEFT, padx=5)
        
        export_btn = tk.Button(
            button_frame,
            text=strings.WORDCLOUD_EXPORT_BUTTON,
            command=self._export_wordcloud,
            bg=colors.ACCENT_BLUE,
            fg=colors.WHITE,
            font=fonts.get_bold_font(),
            padx=20,
            pady=8,
            relief=tk.RAISED,
            cursor="hand2",
            activebackground=colors.ACCENT_BLUE_DARK
        )
        export_btn.pack(side=tk.LEFT, padx=5)
        
        # Status label
        self.status_label = tk.Label(
            control_frame,
            text=strings.WORDCLOUD_READY,
            font=fonts.get_normal_font(),
            bg=colors.WHITE,
            fg=colors.WARNING
        )
        self.status_label.pack(anchor=tk.W, padx=15, pady=(0, 10))
        
        # Wordcloud display area - maximize available space
        display_frame = tk.Frame(main_container, bg=colors.WHITE, relief=tk.RAISED, bd=1)
        display_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        # Configure frame to expand properly
        display_frame.pack_propagate(True)
        
        # Image label (will hold the wordcloud) - with proper sizing
        self.wordcloud_image_label = tk.Label(
            display_frame,
            text=strings.WORDCLOUD_NO_DATA,
            bg=colors.WHITE,
            fg=colors.TEXT_SECONDARY,
            font=fonts.get_normal_font()
        )
        self.wordcloud_image_label.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def _generate_wordcloud(self) -> None:
        """Generate wordcloud in a separate thread"""
        # Check if classification data exists
        if not self.state_manager.has_classification_results():
            messagebox.showwarning(
                strings.WARNING,
                strings.WORDCLOUD_NO_CLASSIFICATION
            )
            return
        
        # Disable button during processing
        self.generate_btn.config(state=tk.DISABLED)
        self.status_label.config(
            text=strings.WORDCLOUD_GENERATING,
            fg=colors.INFO
        )
        sentiment_filter = self.sentiment_var.get()
        if sentiment_filter == "semua":
            sentiment_filter = None
        colormap = self.colormap_var.get()
        
        # Run in separate thread
        self.processing_thread = threading.Thread(
            target=self._generate_wordcloud_thread,
            args=(sentiment_filter, colormap),
            daemon=True
        )
        self.processing_thread.start()
    
    def _generate_wordcloud_thread(self, sentiment_filter, colormap) -> None:
        """Generate wordcloud in background thread"""
        try:
            # Get classification results
            classification_df = self.state_manager.get_classification_results()
            
            if classification_df is None or classification_df.empty:
                self.after(0, self._on_generation_error, strings.WORDCLOUD_NO_DATA_ERROR)
                return
            
            # Check if required columns exist
            # The column name is 'text' from classification results
            if "text" not in classification_df.columns:
                self.after(0, self._on_generation_error, strings.WORDCLOUD_NO_TEXT_COLUMN)
                return
            
            # Generate wordcloud
            # Use 'text' column from predictions_df and 'prediction' for sentiment filtering
            wordcloud = self.wordcloud_generator.generate_from_dataframe(
                classification_df,
                text_column="text",
                colormap=colormap,
                sentiment_filter=sentiment_filter,
                sentiment_column="prediction"
            )
            
            if wordcloud is None:
                self.after(0, self._on_generation_error, strings.WORDCLOUD_GENERATION_FAILED)
                return
            
            self.after(0, self._on_generation_success, wordcloud)
            
        except Exception as e:
            self.after(0, self._on_generation_error, f"Error: {str(e)}")
    
    def _display_wordcloud(self, wordcloud) -> None:
        """Display wordcloud image with optimal sizing"""
        try:
            # Get PIL image from wordcloud
            pil_image = wordcloud.to_image()
            
            # Get available space in label's parent
            # Use larger display size for better visibility
            max_width = 1200  # Increased from 1000
            max_height = 800  # Increased from 700
            
            # Resize image maintaining aspect ratio
            pil_image.thumbnail((max_width, max_height), Image.Resampling.LANCZOS)
            
            # Convert to PhotoImage
            photo_image = ImageTk.PhotoImage(pil_image)
            
            # Update label with proper configuration
            self.wordcloud_image_label.config(image=photo_image, text="")
            self.wordcloud_image_label.image = photo_image  # Keep a reference
            self.current_image_tk = photo_image
            
        except Exception as e:
            print(f"Error displaying wordcloud: {e}")
    
    def _export_wordcloud(self) -> None:
        """Export wordcloud to file"""
        if self.current_wordcloud is None:
            messagebox.showwarning(
                strings.WARNING,
                strings.WORDCLOUD_EXPORT_EMPTY
            )
            return
        
        from tkinter import filedialog
        
        file_path = filedialog.asksaveasfilename(
            defaultextension=".png",
            filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg"), ("All files", "*.*")],
            initialfile="wordcloud.png"
        )
        
        if file_path:
            success = self.wordcloud_generator.save_to_file(self.current_wordcloud, file_path)
            
            if success:
                messagebox.showinfo(
                    strings.SUCCESS,
                    f"{strings.WORDCLOUD_EXPORTED}\n{file_path}"
                )
            else:
                messagebox.showerror(
                    strings.ERROR,
                    strings.WORDCLOUD_EXPORT_FAILED
                )
    
    def _on_generation_success(self, wordcloud) -> None:
        """Handle successful generation"""
        self.current_wordcloud = wordcloud
        self._display_wordcloud(wordcloud)
        self.generate_btn.config(state=tk.NORMAL)
        self.status_label.config(
            text=strings.WORDCLOUD_GENERATED_SUCCESS,
            fg=colors.SUCCESS
        )
    
    def _on_generation_error(self, error_msg: str) -> None:
        """Handle generation error"""
        self.generate_btn.config(state=tk.NORMAL)
        self.status_label.config(
            text=error_msg,
            fg=colors.ERROR
        )
        messagebox.showerror(strings.ERROR, error_msg)
