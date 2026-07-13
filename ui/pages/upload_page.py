"""
Upload Dataset page - handles CSV file upload, preview, column detection, and validation
"""

import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import pandas as pd
from pathlib import Path

from core.state_manager import StateManager
from utils.csv_handler import (
    load_csv, 
    get_column_suggestions, 
    get_dataset_info,
    preview_dataset
)
from utils.validation import validate_dataset, get_validation_report, normalize_label_column
from data.demo_data import get_demo_dataset, get_demo_dataset_info
from ui.styles import colors, fonts
from ui.components.table_widget import TableWidget
from config import strings_id as strings
from ui.components.warning_box import WarningBox
from ui.components.scrollable_frame import ScrollableFrame


class UploadPage(tk.Frame):
    """Page for uploading, previewing, and validating datasets"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg=colors.BG_MAIN, **kwargs)
        self.state_manager = StateManager()
        
        # Current dataset info
        self.current_df = None
        self.current_text_col = None
        self.current_label_col = None
        self.validation_report = None
        
        self._create_widgets()
    
    def _create_widgets(self) -> None:
        """Create upload page widgets"""
        # Create scrollable container
        scroll_container = ScrollableFrame(self, bg=colors.BG_MAIN)
        scroll_container.pack(fill=tk.BOTH, expand=True)
        
        # Main container inside scrollable frame
        main_container = scroll_container.get_inner_frame()
        
        # Title section
        title_label = tk.Label(
            main_container,
            text=strings.UPLOAD_TITLE,
            font=fonts.get_heading_font(),
            bg=colors.BG_MAIN,
            fg=colors.TEXT_PRIMARY
        )
        title_label.pack(anchor=tk.W, pady=(10, 10), padx=15)
        
        description_label = tk.Label(
            main_container,
            text=strings.UPLOAD_DESC,
            font=fonts.get_small_font(),
            bg=colors.BG_MAIN,
            fg=colors.TEXT_SECONDARY,
            wraplength=600,
            justify=tk.LEFT
        )
        description_label.pack(anchor=tk.W, pady=(0, 20), padx=15)
        
        # Upload buttons frame
        button_frame = tk.Frame(main_container, bg=colors.BG_MAIN)
        button_frame.pack(fill=tk.X, pady=(0, 20), padx=15)
        
        # Upload CSV button
        self.upload_btn = tk.Button(
            button_frame,
            text=strings.UPLOAD_BUTTON_FILE,
            command=self._on_upload_csv,
            bg=colors.BUTTON_PRIMARY,
            fg=colors.BUTTON_TEXT,
            font=fonts.get_normal_font(),
            padx=20,
            pady=10,
            relief=tk.RAISED,
            bd=1
        )
        self.upload_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        # Demo dataset button
        self.demo_btn = tk.Button(
            button_frame,
            text=strings.UPLOAD_BUTTON_DEMO,
            command=self._on_load_demo,
            bg=colors.INFO_BLUE,
            fg=colors.BUTTON_TEXT,
            font=fonts.get_normal_font(),
            padx=20,
            pady=10,
            relief=tk.RAISED,
            bd=1
        )
        self.demo_btn.pack(side=tk.LEFT)
        
        # File info frame
        self.file_info_frame = tk.Frame(main_container, bg=colors.WHITE, relief=tk.SUNKEN, bd=1)
        self.file_info_frame.pack(fill=tk.X, pady=(0, 20), padx=15)
        
        self.file_status_label = tk.Label(
            self.file_info_frame,
            text=strings.UPLOAD_NO_FILE,
            font=fonts.get_normal_font(),
            bg=colors.WHITE,
            fg=colors.TEXT_SECONDARY,
            height=2
        )
        self.file_status_label.pack(fill=tk.X, padx=15, pady=10)
        
        # Column selection frame
        self.column_frame = tk.Frame(main_container, bg=colors.WHITE, relief=tk.RAISED, bd=1)
        self.column_frame.pack(fill=tk.X, pady=(0, 20), padx=15)
        
        column_title = tk.Label(
            self.column_frame,
            text=strings.UPLOAD_SELECT_COLUMNS,
            font=fonts.get_bold_font(),
            bg=colors.WHITE,
            fg=colors.TEXT_PRIMARY
        )
        column_title.pack(anchor=tk.W, padx=15, pady=(10, 5))
        
        # Text column selection
        text_col_frame = tk.Frame(self.column_frame, bg=colors.WHITE)
        text_col_frame.pack(fill=tk.X, padx=15, pady=5)
        
        tk.Label(
            text_col_frame,
            text=strings.UPLOAD_TEXT_COLUMN,
            font=fonts.get_normal_font(),
            bg=colors.WHITE,
            fg=colors.TEXT_PRIMARY
        ).pack(side=tk.LEFT)
        
        self.text_col_var = tk.StringVar()
        self.text_col_combo = ttk.Combobox(
            text_col_frame,
            textvariable=self.text_col_var,
            font=fonts.get_normal_font(),
            state='readonly',
            width=30
        )
        self.text_col_combo.pack(side=tk.LEFT, padx=(10, 0))
        self.text_col_combo.bind('<<ComboboxSelected>>', self._on_column_changed)
        
        # Label column selection
        label_col_frame = tk.Frame(self.column_frame, bg=colors.WHITE)
        label_col_frame.pack(fill=tk.X, padx=15, pady=5)
        
        tk.Label(
            label_col_frame,
            text=strings.UPLOAD_LABEL_COLUMN,
            font=fonts.get_normal_font(),
            bg=colors.WHITE,
            fg=colors.TEXT_PRIMARY
        ).pack(side=tk.LEFT)
        
        self.label_col_var = tk.StringVar()
        self.label_col_combo = ttk.Combobox(
            label_col_frame,
            textvariable=self.label_col_var,
            font=fonts.get_normal_font(),
            state='readonly',
            width=30
        )
        self.label_col_combo.pack(side=tk.LEFT, padx=(10, 0))
        self.label_col_combo.bind('<<ComboboxSelected>>', self._on_column_changed)
        
        # Validation results frame
        self.validation_frame = tk.Frame(main_container, bg=colors.WHITE, relief=tk.RAISED, bd=1)
        self.validation_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20), padx=15)
        
        validation_title = tk.Label(
            self.validation_frame,
            text=strings.UPLOAD_VALIDATION_RESULTS,
            font=fonts.get_bold_font(),
            bg=colors.WHITE,
            fg=colors.TEXT_PRIMARY
        )
        validation_title.pack(anchor=tk.W, padx=15, pady=(10, 5))
        
        self.validation_text = tk.Text(
            self.validation_frame,
            height=8,
            font=fonts.get_small_font(),
            bg=colors.CARD_BG,
            fg=colors.TEXT_PRIMARY,
            relief=tk.SUNKEN,
            bd=1
        )
        self.validation_text.pack(fill=tk.BOTH, expand=True, padx=15, pady=(5, 10))
        self.validation_text.config(state=tk.DISABLED)
        
        # Dataset preview frame
        self.preview_frame = tk.Frame(main_container, bg=colors.WHITE, relief=tk.RAISED, bd=1)
        self.preview_frame.pack(fill=tk.BOTH, expand=True, pady=(0, 20), padx=15)
        
        preview_title = tk.Label(
            self.preview_frame,
            text=strings.UPLOAD_DATASET_PREVIEW,
            font=fonts.get_bold_font(),
            bg=colors.WHITE,
            fg=colors.TEXT_PRIMARY
        )
        preview_title.pack(anchor=tk.W, padx=15, pady=(10, 5))
        
        self.preview_table = TableWidget(self.preview_frame, height=6)
        self.preview_table.pack(fill=tk.BOTH, expand=True, padx=15, pady=(5, 10))
        
        # Action buttons frame
        action_frame = tk.Frame(main_container, bg=colors.BG_MAIN)
        action_frame.pack(fill=tk.X, pady=(0, 10), padx=15)
        
        self.submit_btn = tk.Button(
            action_frame,
            text=strings.UPLOAD_CONTINUE_BUTTON,
            command=self._on_submit,
            bg=colors.SUCCESS_GREEN,
            fg=colors.BUTTON_TEXT,
            font=fonts.get_normal_font(),
            padx=20,
            pady=10,
            relief=tk.RAISED,
            bd=1,
            state=tk.DISABLED
        )
        self.submit_btn.pack(side=tk.LEFT, padx=(0, 10))
        
        self.clear_btn = tk.Button(
            action_frame,
            text=strings.UPLOAD_CLEAR_BUTTON,
            command=self._on_clear,
            bg=colors.WARNING_ORANGE,
            fg=colors.BUTTON_TEXT,
            font=fonts.get_normal_font(),
            padx=20,
            pady=10,
            relief=tk.RAISED,
            bd=1
        )
        self.clear_btn.pack(side=tk.LEFT)
    
    def _on_upload_csv(self) -> None:
        """Handle CSV file upload"""
        try:
            file_path = filedialog.askopenfilename(
                title="Select CSV File",
                filetypes=[("CSV files", "*.csv"), ("All files", "*.*")],
                initialdir=str(Path.home() / "Downloads")
            )
            
            if not file_path:
                return
            
            # Load CSV
            df = load_csv(file_path)
            
            if df is None or df.empty:
                messagebox.showerror("Error", "Selected file is empty or could not be read.")
                return
            
            # Store DataFrame
            self.current_df = df
            
            # Get column suggestions
            columns, text_col, label_col = get_column_suggestions(df)
            
            # Update dropdowns
            self.text_col_combo['values'] = columns
            self.label_col_combo['values'] = columns
            
            # Set suggested values
            if text_col:
                self.text_col_var.set(text_col)
                self.current_text_col = text_col
            
            if label_col:
                self.label_col_var.set(label_col)
                self.current_label_col = label_col
            
            # Update file status
            file_name = Path(file_path).name
            self.file_status_label.config(
                text=f"✓ Loaded: {file_name}\n"
                     f"Rows: {len(df)} | Columns: {len(df.columns)}",
                fg=colors.SUCCESS_GREEN
            )
            
            # Perform validation and update display
            self._perform_validation()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load CSV file: {str(e)}")
    
    def _on_load_demo(self) -> None:
        """Load demo dataset"""
        try:
            # Load demo data
            df = get_demo_dataset()
            self.current_df = df
            
            # Get demo info
            demo_info = get_demo_dataset_info()
            text_col = demo_info['text_column']
            label_col = demo_info['label_column']
            
            # Update columns
            columns = df.columns.tolist()
            self.text_col_combo['values'] = columns
            self.label_col_combo['values'] = columns
            
            self.text_col_var.set(text_col)
            self.current_text_col = text_col
            
            self.label_col_var.set(label_col)
            self.current_label_col = label_col
            
            # Update file status
            self.file_status_label.config(
                text=f"⭐ Demo Dataset Loaded\n"
                     f"Rows: {len(df)} | Columns: {len(df.columns)}",
                fg=colors.INFO_BLUE
            )
            
            # Save to state manager immediately (IMPORTANT: for preprocessing/classification workflow)
            # Convert demo_info to proper dataset_info format with complete metadata
            dataset_info = get_dataset_info(df, text_col, label_col)
            self._save_dataset_to_state(df, dataset_info)
            
            # Perform validation
            self._perform_validation()
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load demo dataset: {str(e)}")
    
    def _on_column_changed(self, event=None) -> None:
        """Handle column selection change"""
        self.current_text_col = self.text_col_var.get() or None
        self.current_label_col = self.label_col_var.get() or None
        self._perform_validation()
    
    def _perform_validation(self) -> None:
        """Perform dataset validation"""
        if self.current_df is None or not self.current_text_col or not self.current_label_col:
            self.validation_report = None
            self.validation_text.config(state=tk.NORMAL)
            self.validation_text.delete('1.0', tk.END)
            self.validation_text.config(state=tk.DISABLED)
            self.submit_btn.config(state=tk.DISABLED)
            self._update_preview()
            return
        
        try:
            # Validate dataset
            is_valid, errors = validate_dataset(
                self.current_df,
                self.current_text_col,
                self.current_label_col
            )
            
            # Get detailed report
            report = get_validation_report(
                self.current_df,
                self.current_text_col,
                self.current_label_col
            )
            
            self.validation_report = report
            
            # Display validation results
            validation_text = ""
            
            if is_valid:
                validation_text += "✓ Dataset is valid and ready for processing!\n\n"
            else:
                validation_text += "⚠ Validation issues found:\n"
                for error in errors:
                    validation_text += f"  • {error}\n"
                validation_text += "\n"
            
            # Add missing values summary
            missing = report['missing_values']
            if missing['missing_cells'] > 0:
                validation_text += f"Missing Values: {missing['missing_cells']} cells "
                validation_text += f"({missing['missing_percentage']:.1f}%)\n"
            
            # Add duplicate info
            duplicates = report['duplicates']
            if duplicates['has_duplicates']:
                validation_text += f"Duplicates Found: {duplicates['duplicate_count']} duplicate entries\n"
            else:
                validation_text += "Duplicates: None\n"
            
            # Add label distribution
            df_labels = self.current_df[self.current_label_col].value_counts()
            validation_text += "\nLabel Distribution:\n"
            for label, count in df_labels.items():
                percentage = (count / len(self.current_df)) * 100
                validation_text += f"  {label}: {count} ({percentage:.1f}%)\n"
            
            self.validation_text.config(state=tk.NORMAL)
            self.validation_text.delete('1.0', tk.END)
            self.validation_text.insert('1.0', validation_text)
            self.validation_text.config(state=tk.DISABLED)
            
            # Enable/disable submit button
            self.submit_btn.config(state=tk.NORMAL if is_valid else tk.DISABLED)
            
            # Update preview
            self._update_preview()
            
        except Exception as e:
            self.validation_report = None
            self.validation_text.config(state=tk.NORMAL)
            self.validation_text.delete('1.0', tk.END)
            self.validation_text.insert('1.0', f"Error during validation: {str(e)}")
            self.validation_text.config(state=tk.DISABLED)
            self.submit_btn.config(state=tk.DISABLED)
    
    def _update_preview(self) -> None:
        """Update dataset preview table"""
        if self.current_df is None or not self.current_text_col or not self.current_label_col:
            self.preview_table.clear()
            return
        
        try:
            preview_df = preview_dataset(
                self.current_df,
                self.current_text_col,
                self.current_label_col,
                rows=5
            )
            
            self.preview_table.display_dataframe(preview_df)
        except Exception as e:
            print(f"Error updating preview: {str(e)}")
    
    def _on_submit(self) -> None:
        """Submit dataset and save to state manager"""
        try:
            # Validate one more time
            is_valid, errors = validate_dataset(
                self.current_df,
                self.current_text_col,
                self.current_label_col
            )
            
            if not is_valid:
                messagebox.showerror(
                    "Validation Error",
                    "Dataset validation failed. Please fix the issues before continuing."
                )
                return
            
            # Get dataset info
            dataset_info = get_dataset_info(
                self.current_df,
                self.current_text_col,
                self.current_label_col
            )
            
            self._save_dataset_to_state(self.current_df, dataset_info)
            
            messagebox.showinfo(
                "Success",
                f"Dataset successfully loaded!\n\n"
                f"Rows: {len(self.current_df)}\n"
                f"Text Column: {self.current_text_col}\n"
                f"Label Column: {self.current_label_col}"
            )
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to submit dataset: {str(e)}")
    
    def _save_dataset_to_state(self, df: pd.DataFrame, dataset_info: dict) -> None:
        """Save a new dataset and clear results derived from the previous one."""
        text_col = dataset_info.get('text_column')
        label_col = dataset_info.get('label_column')
        state_df = normalize_label_column(df, label_col) if label_col else df.copy()
        state_dataset_info = (
            get_dataset_info(state_df, text_col, label_col)
            if text_col and label_col
            else dataset_info
        )

        self.state_manager.update_state({
            'raw_dataset': state_df,
            'dataset_info': state_dataset_info
        })
    
    def _on_clear(self) -> None:
        """Clear all data"""
        self.state_manager.update_state({
            'raw_dataset': None,
            'processed_dataset': None,
            'preprocessing_stats': {},
            'model': None,
            'trainer': None,
            'tfidf_vectorizer': None,
            'predictions': None,
            'probabilities': None,
            'predictions_df': None,
            'metrics': {},
            'confusion_matrix': None,
            'dataset_info': {}
        })
        
        self.current_df = None
        self.current_text_col = None
        self.current_label_col = None
        self.validation_report = None
        
        self.file_status_label.config(
            text=strings.UPLOAD_NO_FILE,
            fg=colors.TEXT_SECONDARY
        )
        
        self.text_col_var.set("")
        self.label_col_var.set("")
        self.text_col_combo['values'] = []
        self.label_col_combo['values'] = []
        
        self.validation_text.config(state=tk.NORMAL)
        self.validation_text.delete('1.0', tk.END)
        self.validation_text.config(state=tk.DISABLED)
        
        self.preview_table.clear()
        self.submit_btn.config(state=tk.DISABLED)
