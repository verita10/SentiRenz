"""
Preprocessing page - shows text preprocessing pipeline with statistics and visualization
"""

import tkinter as tk
from tkinter import messagebox, ttk
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import threading

from core.state_manager import StateManager
from preprocessing.preprocessing_pipeline import preprocess_pipeline
from preprocessing.statistics import get_statistics_summary
from visualization.preprocessing_chart import (
    create_top_tokens_chart,
    create_text_statistics_chart
)
from ui.styles import colors, fonts
from ui.components.table_widget import TableWidget
from config import strings_id as strings


class PreprocessingPage(tk.Frame):
    """Page for text preprocessing configuration and execution"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg=colors.BG_MAIN, **kwargs)
        self.state_manager = StateManager()
        self.preprocessing_thread = None
        self.is_processing = False
        
        self._create_widgets()
    
    def _create_widgets(self) -> None:
        """Create preprocessing page widgets"""
        from ui.components.scrollable_frame import ScrollableFrame
        
        # Create scrollable container
        scroll_container = ScrollableFrame(self, bg=colors.BG_MAIN)
        scroll_container.pack(fill=tk.BOTH, expand=True)
        
        # Main container inside scrollable frame
        main_container = scroll_container.get_inner_frame()
        
        # Title
        title = tk.Label(
            main_container,
            text=strings.PREPROCESSING_TITLE,
            font=fonts.get_heading_font(),
            bg=colors.BG_MAIN,
            fg=colors.TEXT_PRIMARY
        )
        title.pack(anchor=tk.W, padx=15, pady=(10, 5))
        
        # Description
        description = tk.Label(
            main_container,
            text=strings.PREPROCESSING_DESC_FULL,
            font=fonts.get_small_font(),
            bg=colors.BG_MAIN,
            fg=colors.TEXT_SECONDARY,
            wraplength=700,
            justify=tk.LEFT
        )
        description.pack(anchor=tk.W, padx=15, pady=(0, 15))
        
        # Control buttons frame
        button_frame = tk.Frame(main_container, bg=colors.BG_MAIN)
        button_frame.pack(fill=tk.X, padx=15, pady=(0, 15))
        
        # Start preprocessing button
        self.process_btn = tk.Button(
            button_frame,
            text=strings.PREPROCESSING_BUTTON_START,
            command=self._on_start_preprocessing,
            bg=colors.SUCCESS_GREEN,
            fg=colors.BUTTON_TEXT,
            font=fonts.get_normal_font(),
            padx=20,
            pady=10,
            relief=tk.RAISED,
            bd=1,
            state=tk.DISABLED
        )
        self.process_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Clear results button
        self.clear_btn = tk.Button(
            button_frame,
            text=strings.PREPROCESSING_BUTTON_CLEAR,
            command=self._on_clear_results,
            bg=colors.WARNING_ORANGE,
            fg=colors.BUTTON_TEXT,
            font=fonts.get_normal_font(),
            padx=20,
            pady=10,
            relief=tk.RAISED,
            bd=1
        )
        self.clear_btn.pack(side=tk.LEFT)
        
        # Status label
        self.status_label = tk.Label(
            main_container,
            text=strings.PREPROCESSING_READY,
            font=fonts.get_normal_font(),
            bg=colors.BG_MAIN,
            fg=colors.TEXT_SECONDARY
        )
        self.status_label.pack(anchor=tk.W, padx=15, pady=(0, 10))
        
        # Main notebook for tabs
        self.notebook = ttk.Notebook(main_container)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))
        
        # Tab 1: Preprocessing Pipeline
        self.pipeline_frame = tk.Frame(self.notebook, bg=colors.WHITE)
        self.notebook.add(self.pipeline_frame, text=strings.PREPROCESSING_TAB_PIPELINE)
        self._create_pipeline_tab()
        
        # Tab 2: Statistics
        self.stats_frame = tk.Frame(self.notebook, bg=colors.WHITE)
        self.notebook.add(self.stats_frame, text=strings.PREPROCESSING_TAB_STATISTICS)
        self._create_stats_tab()
        
        # Tab 3: Top Words
        self.words_frame = tk.Frame(self.notebook, bg=colors.WHITE)
        self.notebook.add(self.words_frame, text=strings.PREPROCESSING_TAB_TOP_WORDS)
        self._create_words_tab()
        
        # Tab 4: Preview
        self.preview_frame = tk.Frame(self.notebook, bg=colors.WHITE)
        self.notebook.add(self.preview_frame, text=strings.PREPROCESSING_TAB_PREVIEW)
        self._create_preview_tab()
    
    def _create_pipeline_tab(self) -> None:
        """Create preprocessing pipeline display tab"""
        from ui.components.scrollable_frame import ScrollableFrame
        
        # Create scrollable container
        scroll_container = ScrollableFrame(self.pipeline_frame, bg=colors.WHITE)
        scroll_container.pack(fill=tk.BOTH, expand=True)
        
        # Main container inside scrollable frame
        main_container = scroll_container.get_inner_frame()
        
        # Title
        title = tk.Label(
            main_container,
            text=strings.PREPROCESSING_PIPELINE_TITLE,
            font=fonts.get_bold_font(),
            bg=colors.WHITE,
            fg=colors.TEXT_PRIMARY
        )
        title.pack(anchor=tk.W, padx=15, pady=(10, 10))
        
        # Steps display
        steps = [
            ("1", "Case Folding", "Convert text to lowercase"),
            ("2", "Text Cleaning", "Remove URLs, mentions, hashtags, numbers, emojis, punctuation"),
            ("3", "Tokenization", "Split text into individual words using NLTK"),
            ("4", "Stopword Removal", "Remove common Indonesian words (NLTK + custom)"),
            ("5", "Stemming", "Reduce words to root form using Sastrawi"),
        ]
        
        for step_num, step_name, step_desc in steps:
            step_frame = tk.Frame(main_container, bg=colors.CARD_BG, relief=tk.RAISED, bd=1)
            step_frame.pack(fill=tk.X, padx=15, pady=5)
            
            # Step number and name
            header_frame = tk.Frame(step_frame, bg=colors.CARD_BG)
            header_frame.pack(fill=tk.X, padx=10, pady=(5, 2))
            
            step_label = tk.Label(
                header_frame,
                text=f"Step {step_num}: {step_name}",
                font=fonts.get_bold_font(),
                bg=colors.CARD_BG,
                fg=colors.PRIMARY_PURPLE
            )
            step_label.pack(anchor=tk.W)
            
            # Step description
            desc_label = tk.Label(
                step_frame,
                text=step_desc,
                font=fonts.get_small_font(),
                bg=colors.CARD_BG,
                fg=colors.TEXT_SECONDARY,
                wraplength=600,
                justify=tk.LEFT
            )
            desc_label.pack(anchor=tk.W, padx=10, pady=(0, 5))
    
    def _create_stats_tab(self) -> None:
        """Create statistics display tab"""
        text_container = tk.Frame(self.stats_frame, bg=colors.WHITE)
        text_container.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        text_container.grid_rowconfigure(0, weight=1)
        text_container.grid_columnconfigure(0, weight=1)

        self.stats_text = tk.Text(
            text_container,
            height=20,
            font=fonts.get_mono_font(),
            bg=colors.CARD_BG,
            fg=colors.TEXT_PRIMARY,
            relief=tk.SUNKEN,
            bd=1
        )
        self.stats_text.grid(row=0, column=0, sticky="nsew")
        self.stats_text.config(state=tk.DISABLED)
        
        scrollbar = tk.Scrollbar(text_container, command=self.stats_text.yview)
        scrollbar.grid(row=0, column=1, sticky="ns")
        self.stats_text.config(yscrollcommand=scrollbar.set)
    
    def _create_words_tab(self) -> None:
        """Create top words visualization tab"""
        from ui.components.scrollable_frame import ScrollableFrame
        
        # Create scrollable container
        scroll_container = ScrollableFrame(self.words_frame, bg=colors.WHITE)
        scroll_container.pack(fill=tk.BOTH, expand=True)
        
        # Main container inside scrollable frame
        main_container = scroll_container.get_inner_frame()
        
        self.words_canvas_frame = tk.Frame(main_container, bg=colors.WHITE)
        self.words_canvas_frame.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        self.words_placeholder = tk.Label(
            self.words_canvas_frame,
            text=strings.PREPROCESSING_NO_DATA,
            font=fonts.get_normal_font(),
            bg=colors.WHITE,
            fg=colors.TEXT_SECONDARY
        )
        self.words_placeholder.pack(fill=tk.BOTH, expand=True)
    
    def _create_preview_tab(self) -> None:
        """Create preprocessed data preview tab"""
        from ui.components.scrollable_frame import ScrollableFrame
        
        # Create scrollable container
        scroll_container = ScrollableFrame(self.preview_frame, bg=colors.WHITE)
        scroll_container.pack(fill=tk.BOTH, expand=True)
        
        # Main container inside scrollable frame
        main_container = scroll_container.get_inner_frame()
        
        # Info label
        info_label = tk.Label(
            main_container,
            text=strings.PREPROCESSING_DATA_PREVIEW,
            font=fonts.get_bold_font(),
            bg=colors.WHITE,
            fg=colors.TEXT_PRIMARY
        )
        info_label.pack(anchor=tk.W, padx=15, pady=(10, 10))
        
        # Table
        self.preview_table = TableWidget(main_container, height=10)
        self.preview_table.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))
    
    def _check_dataset_ready(self) -> bool:
        """Check if dataset is ready for preprocessing"""
        raw_df = self.state_manager.get_state('raw_dataset')
        dataset_info = self.state_manager.get_state('dataset_info')
        
        if raw_df is None or raw_df.empty:
            self.status_label.config(text="⚠ No dataset loaded. Upload a dataset first.", fg=colors.ERROR_RED)
            return False
        
        if dataset_info is None:
            self.status_label.config(text="⚠ Dataset info missing. Try uploading again.", fg=colors.ERROR_RED)
            return False
        
        self.process_btn.config(state=tk.NORMAL)
        self.status_label.config(text="✓ Dataset loaded and ready for preprocessing", fg=colors.SUCCESS_GREEN)
        return True
    
    def _on_start_preprocessing(self) -> None:
        """Start preprocessing in background thread"""
        if self.is_processing:
            messagebox.showwarning("Processing", "Preprocessing is already in progress")
            return
        
        raw_df = self.state_manager.get_state('raw_dataset')
        dataset_info = self.state_manager.get_state('dataset_info')
        
        if raw_df is None or dataset_info is None:
            messagebox.showerror("Error", "Dataset not available")
            return
        
        text_column = dataset_info.get('text_column')
        if not text_column:
            messagebox.showerror("Error", "Text column not specified")
            return
        
        # Disable button and show processing status
        self.process_btn.config(state=tk.DISABLED)
        self.is_processing = True
        self.status_label.config(text="⏳ Preprocessing in progress...", fg=colors.INFO_BLUE)
        self.update()
        
        # Run preprocessing in background thread
        self.preprocessing_thread = threading.Thread(
            target=self._preprocess_background,
            args=(raw_df, text_column),
            daemon=True
        )
        self.preprocessing_thread.start()
    
    def _preprocess_background(self, df, text_column) -> None:
        """Run preprocessing in background"""
        try:
            result = preprocess_pipeline(df, text_column)
            
            if result['success']:
                # Save to state manager
                self.state_manager.reset_model()
                self.state_manager.update_state({
                    'processed_dataset': result['processed_dataframe'],
                    'preprocessing_stats': result['statistics']
                })
                
                # Update UI
                self.after(0, self._on_preprocessing_complete, result)
            else:
                self.after(0, self._on_preprocessing_error, result['error'])
        
        except Exception as e:
            self.after(0, self._on_preprocessing_error, str(e))
    
    def _on_preprocessing_complete(self, result) -> None:
        """Handle preprocessing completion"""
        try:
            stats = result['statistics']
            processed_df = result['processed_dataframe']
            
            # Update status
            self.status_label.config(
                text=f"✓ Preprocessing complete! Processed {stats['total_rows_processed']} rows",
                fg=colors.SUCCESS_GREEN
            )
            
            # Update statistics tab
            self._update_stats_display(stats)
            
            # Update words visualization
            self._update_words_chart(stats)
            
            # Update preview
            self._update_preview(processed_df)
            
            # Enable button
            self.process_btn.config(state=tk.NORMAL)
            self.is_processing = False
            
            messagebox.showinfo("Success", f"Preprocessing complete!\nProcessed {stats['total_rows_processed']} rows")
        
        except Exception as e:
            messagebox.showerror("Error", f"Error displaying results: {str(e)}")
            self.is_processing = False
            self.process_btn.config(state=tk.NORMAL)
    
    def _on_preprocessing_error(self, error_msg) -> None:
        """Handle preprocessing error"""
        messagebox.showerror("Preprocessing Error", f"Error during preprocessing:\n{error_msg}")
        self.status_label.config(text=f"✗ Error: {error_msg}", fg=colors.ERROR_RED)
        self.process_btn.config(state=tk.NORMAL)
        self.is_processing = False
    
    def _update_stats_display(self, stats) -> None:
        """Update statistics display"""
        stats_text = (
            "=== PREPROCESSING STATISTICS ===\n\n"
            f"Total Rows Processed: {stats['total_rows_processed']}\n"
            f"Total Original Characters: {stats['total_original_characters']}\n"
            f"Total Final Tokens: {stats['total_final_tokens']}\n"
            f"Total Tokens Removed: {stats['total_tokens_removed']}\n"
            f"Average Tokens per Row: {stats['average_tokens_per_row']}\n"
            f"Unique Tokens: {stats['unique_tokens']}\n\n"
        )
        
        self.stats_text.config(state=tk.NORMAL)
        self.stats_text.delete('1.0', tk.END)
        self.stats_text.insert('1.0', stats_text)
        self.stats_text.config(state=tk.DISABLED)
    
    def _update_words_chart(self, stats) -> None:
        """Update top words visualization"""
        try:
            # Clear previous chart
            for widget in self.words_canvas_frame.winfo_children():
                widget.destroy()
            
            if stats['top_20_tokens']:
                # Create figure
                fig = create_top_tokens_chart(
                    stats['top_20_tokens'],
                    title="Top 20 Most Frequent Tokens After Preprocessing"
                )
                
                # Display in tkinter
                canvas = FigureCanvasTkAgg(fig, master=self.words_canvas_frame)
                canvas.draw()
                canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
            else:
                label = tk.Label(
                    self.words_canvas_frame,
                    text=strings.PREPROCESSING_NO_TOKENS,
                    font=fonts.get_normal_font(),
                    bg=colors.WHITE,
                    fg=colors.TEXT_SECONDARY
                )
                label.pack(fill=tk.BOTH, expand=True)
        
        except Exception as e:
            label = tk.Label(
                self.words_canvas_frame,
                text=f"Error creating chart: {str(e)}",
                font=fonts.get_normal_font(),
                bg=colors.WHITE,
                fg=colors.ERROR_RED
            )
            label.pack(fill=tk.BOTH, expand=True)
    
    def _update_preview(self, processed_df) -> None:
        """Update preview table"""
        try:
            # Show first 20 rows with original and preprocessed text
            preview_cols = [
                col for col in processed_df.columns
                if col in ['teks_ulasan', 'preprocessed_text', 'label']
            ]
            
            if preview_cols:
                preview_data = processed_df[preview_cols].head(20)
                self.preview_table.display_dataframe(preview_data)
        
        except Exception as e:
            print(f"Error updating preview: {str(e)}")
    
    def _on_clear_results(self) -> None:
        """Clear all preprocessing results"""
        self.state_manager.reset_preprocessing()
        
        # Clear displays
        self.stats_text.config(state=tk.NORMAL)
        self.stats_text.delete('1.0', tk.END)
        self.stats_text.config(state=tk.DISABLED)
        
        for widget in self.words_canvas_frame.winfo_children():
            widget.destroy()
        
        self.words_placeholder = tk.Label(
            self.words_canvas_frame,
            text=strings.PREPROCESSING_NO_DATA,
            font=fonts.get_normal_font(),
            bg=colors.WHITE,
            fg=colors.TEXT_SECONDARY
        )
        self.words_placeholder.pack(fill=tk.BOTH, expand=True)
        
        self.preview_table.clear()
        
        self.status_label.config(
            text=strings.PREPROCESSING_RESULTS_CLEARED,
            fg=colors.TEXT_SECONDARY
        )
    
    def update_page(self) -> None:
        """Update page when dataset is loaded"""
        self._check_dataset_ready()
    
    def refresh(self) -> None:
        """Refresh page display"""
        self.update_page()
