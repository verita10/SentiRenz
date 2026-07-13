"""
Confusion Matrix Chart - Visualize model confusion matrix as heatmap
"""

import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np
import pandas as pd
import seaborn as sns


class ConfusionMatrixChart:
    """
    Widget for displaying confusion matrix as a heatmap visualization.
    """
    
    def __init__(self, parent, confusion_matrix_data=None, labels=None):
        """
        Initialize confusion matrix chart.
        
        Args:
            parent: Parent tkinter widget
            confusion_matrix_data: 2D numpy array or DataFrame with confusion matrix
            labels: List of class labels (default: ['negatif', 'netral', 'positif'])
        """
        self.parent = parent
        self.confusion_matrix_data = confusion_matrix_data
        self.labels = labels or ['negatif', 'netral', 'positif']
        self.figure = None
        self.canvas = None
    
    def create_widget(self):
        """
        Create the confusion matrix chart widget.
        
        Returns:
            tk.Frame: Frame containing the chart
        """
        frame = tk.Frame(self.parent, bg='white')
        self.canvas = frame
        return frame
    
    def plot(self, confusion_matrix_data=None, labels=None):
        """
        Plot the confusion matrix heatmap.
        
        Args:
            confusion_matrix_data: 2D array with confusion matrix
            labels: List of class labels
        """
        if confusion_matrix_data is not None:
            self.confusion_matrix_data = confusion_matrix_data
        if labels is not None:
            self.labels = labels
        
        if self.confusion_matrix_data is None:
            return
        
        try:
            # Convert to DataFrame for better labeling
            if isinstance(self.confusion_matrix_data, np.ndarray):
                cm_df = pd.DataFrame(
                    self.confusion_matrix_data,
                    index=self.labels,
                    columns=self.labels
                )
            else:
                cm_df = self.confusion_matrix_data
            
            # Clear previous widgets from parent frame
            for widget in self.parent.winfo_children():
                widget.destroy()
            
            # Create figure
            self.figure = Figure(figsize=(6, 5), dpi=100)
            ax = self.figure.add_subplot(111)
            
            # Create heatmap
            sns.heatmap(
                cm_df,
                annot=True,
                fmt='d',
                cmap='Blues',
                ax=ax,
                cbar_kws={'label': 'Count'},
                linewidths=0.5,
                linecolor='gray'
            )
            
            ax.set_title('Confusion Matrix', fontsize=14, fontweight='bold', pad=20)
            ax.set_ylabel('True Label', fontsize=12)
            ax.set_xlabel('Predicted Label', fontsize=12)
            
            self.figure.tight_layout()
            
            # Draw on canvas - use parent frame directly
            canvas = FigureCanvasTkAgg(self.figure, master=self.parent)
            canvas.draw()
            canvas.get_tk_widget().pack(fill='both', expand=True)
        
        except Exception as e:
            messagebox.showerror("Error", f"Failed to plot confusion matrix: {str(e)}")
    
    def get_figure(self):
        """
        Get matplotlib figure object.
        
        Returns:
            matplotlib.figure.Figure: Figure object
        """
        return self.figure
    
    def save_figure(self, filepath):
        """
        Save the confusion matrix chart to file.
        
        Args:
            filepath: Path to save the figure
        """
        if self.figure is None:
            raise ValueError("No figure to save. Plot first using plot()")
        
        self.figure.savefig(filepath, dpi=150, bbox_inches='tight')
    
    @staticmethod
    def create_static_figure(confusion_matrix_data, labels=None):
        """
        Create a standalone matplotlib figure (for non-Tkinter use).
        
        Args:
            confusion_matrix_data: 2D array with confusion matrix
            labels: List of class labels
            
        Returns:
            matplotlib.figure.Figure: Figure object
        """
        labels = labels or ['negatif', 'netral', 'positif']
        
        if isinstance(confusion_matrix_data, np.ndarray):
            cm_df = pd.DataFrame(
                confusion_matrix_data,
                index=labels,
                columns=labels
            )
        else:
            cm_df = confusion_matrix_data
        
        figure = Figure(figsize=(6, 5), dpi=100)
        ax = figure.add_subplot(111)
        
        sns.heatmap(
            cm_df,
            annot=True,
            fmt='d',
            cmap='Blues',
            ax=ax,
            cbar_kws={'label': 'Count'},
            linewidths=0.5,
            linecolor='gray'
        )
        
        ax.set_title('Confusion Matrix', fontsize=14, fontweight='bold', pad=20)
        ax.set_ylabel('True Label', fontsize=12)
        ax.set_xlabel('Predicted Label', fontsize=12)
        
        figure.tight_layout()
        return figure
