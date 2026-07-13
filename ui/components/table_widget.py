"""
Table widget for displaying data in a tabular format
"""

import tkinter as tk
from tkinter import ttk
import pandas as pd
from ui.styles import colors, fonts


class TableWidget(tk.Frame):
    """Widget for displaying tabular data"""
    
    def __init__(self, parent, height=10, columns=None, column_widths=None, **kwargs):
        super().__init__(parent, bg=colors.WHITE, **kwargs)
        
        self.height = height
        self.columns = columns or []
        self.column_widths = column_widths or {}
        self._create_widgets()
    
    def _create_widgets(self) -> None:
        """Create table widgets"""
        # Create treeview with scrollbars
        frame = tk.Frame(self, bg=colors.WHITE)
        frame.pack(fill=tk.BOTH, expand=True)
        
        # Scrollbars
        vsb = ttk.Scrollbar(frame, orient=tk.VERTICAL)
        hsb = ttk.Scrollbar(frame, orient=tk.HORIZONTAL)
        
        # Treeview
        self.tree = ttk.Treeview(
            frame,
            height=self.height,
            yscrollcommand=vsb.set,
            xscrollcommand=hsb.set
        )
        
        vsb.config(command=self.tree.yview)
        hsb.config(command=self.tree.xview)
        
        # Grid layout
        self.tree.grid(row=0, column=0, sticky='nsew')
        vsb.grid(row=0, column=1, sticky='ns')
        hsb.grid(row=1, column=0, sticky='ew')
        
        frame.grid_rowconfigure(0, weight=1)
        frame.grid_columnconfigure(0, weight=1)
    
    def display_dataframe(self, df: pd.DataFrame) -> None:
        """
        Display a DataFrame in the table
        
        Args:
            df: DataFrame to display
        """
        # Clear existing data
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        if df.empty:
            return
        
        # Set up columns
        columns = list(df.columns)
        self.tree['columns'] = columns
        
        # Format columns
        self.tree.column('#0', width=0, stretch=tk.NO)
        for col in columns:
            width = self.column_widths.get(col, 100)
            self.tree.column(col, anchor=tk.W, width=width)
        
        # Create headings
        self.tree.heading('#0', text='', anchor=tk.W)
        for col in columns:
            self.tree.heading(col, text=col, anchor=tk.W)
        
        # Add rows
        for idx, row in df.iterrows():
            values = [self._format_cell_value(row[col]) for col in columns]
            self.tree.insert(parent='', index='end', iid=idx, text='', values=values)
    
    def _format_cell_value(self, value) -> str:
        """Format a DataFrame cell value for Treeview display."""
        if pd.api.types.is_scalar(value) and pd.isna(value):
            return ""
        return str(value)
    
    def clear(self) -> None:
        """Clear all data from table"""
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        self.tree['columns'] = []
