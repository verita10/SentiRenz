"""
Evaluation Charts - Visualize model performance metrics and class distribution
"""

import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure
import numpy as np
import pandas as pd


class MetricsChart:
    """
    Widget for displaying performance metrics as bar charts.
    """
    
    def __init__(self, parent):
        """Initialize metrics chart"""
        self.parent = parent
        self.figure = None
        self.canvas_widget = None
    
    def create_widget(self):
        """Create the metrics chart widget"""
        frame = tk.Frame(self.parent, bg='white')
        return frame
    
    def plot_metrics(self, metrics_dict, canvas_frame):
        """
        Plot performance metrics as bar chart.
        
        Args:
            metrics_dict: Dict with keys 'accuracy', 'precision_macro', 'recall_macro', 'f1_macro'
            canvas_frame: Tkinter frame to draw chart in
        """
        try:
            # Extract metrics
            metric_names = ['Accuracy', 'Precision', 'Recall', 'F1-Score']
            metric_values = [
                metrics_dict.get('accuracy', 0),
                metrics_dict.get('precision_macro', 0),
                metrics_dict.get('recall_macro', 0),
                metrics_dict.get('f1_macro', 0)
            ]
            
            # Create figure
            self.figure = Figure(figsize=(8, 5), dpi=100)
            ax = self.figure.add_subplot(111)
            
            # Create bar chart
            colors = ['#1f77b4', '#ff7f0e', '#2ca02c', '#d62728']
            bars = ax.bar(metric_names, metric_values, color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)
            
            # Add value labels on bars
            for bar, value in zip(bars, metric_values):
                height = bar.get_height()
                ax.text(bar.get_x() + bar.get_width()/2., height,
                       f'{value:.4f}',
                       ha='center', va='bottom', fontweight='bold')
            
            ax.set_ylabel('Score', fontsize=11, fontweight='bold')
            ax.set_title('Model Performance Metrics', fontsize=13, fontweight='bold', pad=15)
            ax.set_ylim(0, 1.1)
            ax.grid(axis='y', alpha=0.3, linestyle='--')
            
            self.figure.tight_layout()
            
            # Draw on canvas
            self._draw_on_canvas(canvas_frame)
        
        except Exception as e:
            messagebox.showerror("Error", f"Failed to plot metrics: {str(e)}")
    
    def plot_per_class_metrics(self, metrics_dict, canvas_frame):
        """
        Plot per-class metrics (Precision, Recall, F1).
        
        Args:
            metrics_dict: Dict with 'precision', 'recall', 'f1' keys containing per-class values
            canvas_frame: Tkinter frame to draw chart in
        """
        try:
            # Extract per-class metrics
            classes = list(metrics_dict.get('precision', {}).keys())
            precision_vals = [metrics_dict['precision'].get(c, 0) for c in classes]
            recall_vals = [metrics_dict['recall'].get(c, 0) for c in classes]
            f1_vals = [metrics_dict['f1'].get(c, 0) for c in classes]
            
            # Create figure with 3 subplots
            self.figure = Figure(figsize=(12, 4), dpi=100)
            
            # Precision chart
            ax1 = self.figure.add_subplot(131)
            bars1 = ax1.bar(classes, precision_vals, color=['#FF6B6B', '#4ECDC4', '#45B7D1'], alpha=0.8, edgecolor='black')
            ax1.set_ylabel('Score', fontsize=10)
            ax1.set_title('Precision by Class', fontsize=11, fontweight='bold')
            ax1.set_ylim(0, 1.1)
            for bar, val in zip(bars1, precision_vals):
                ax1.text(bar.get_x() + bar.get_width()/2., val, f'{val:.3f}', ha='center', va='bottom', fontsize=9)
            
            # Recall chart
            ax2 = self.figure.add_subplot(132)
            bars2 = ax2.bar(classes, recall_vals, color=['#FF6B6B', '#4ECDC4', '#45B7D1'], alpha=0.8, edgecolor='black')
            ax2.set_ylabel('Score', fontsize=10)
            ax2.set_title('Recall by Class', fontsize=11, fontweight='bold')
            ax2.set_ylim(0, 1.1)
            for bar, val in zip(bars2, recall_vals):
                ax2.text(bar.get_x() + bar.get_width()/2., val, f'{val:.3f}', ha='center', va='bottom', fontsize=9)
            
            # F1 chart
            ax3 = self.figure.add_subplot(133)
            bars3 = ax3.bar(classes, f1_vals, color=['#FF6B6B', '#4ECDC4', '#45B7D1'], alpha=0.8, edgecolor='black')
            ax3.set_ylabel('Score', fontsize=10)
            ax3.set_title('F1-Score by Class', fontsize=11, fontweight='bold')
            ax3.set_ylim(0, 1.1)
            for bar, val in zip(bars3, f1_vals):
                ax3.text(bar.get_x() + bar.get_width()/2., val, f'{val:.3f}', ha='center', va='bottom', fontsize=9)
            
            self.figure.tight_layout()
            self._draw_on_canvas(canvas_frame)
        
        except Exception as e:
            messagebox.showerror("Error", f"Failed to plot per-class metrics: {str(e)}")
    
    def _draw_on_canvas(self, canvas_frame):
        """Draw figure on tkinter canvas"""
        # Clear previous widgets
        for widget in canvas_frame.winfo_children():
            widget.destroy()
        
        # Create new canvas
        chart_canvas = FigureCanvasTkAgg(self.figure, master=canvas_frame)
        chart_canvas.draw()
        chart_canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)


class DistributionChart:
    """
    Widget for displaying class distribution.
    """
    
    def __init__(self, parent):
        """Initialize distribution chart"""
        self.parent = parent
        self.figure = None
        self.canvas_widget = None
    
    def create_widget(self):
        """Create the distribution chart widget"""
        frame = tk.Frame(self.parent, bg='white')
        return frame
    
    def plot_train_test_distribution(self, train_dist, test_dist, classes=None, canvas_frame=None):
        """
        Plot train vs test distribution.
        
        Args:
            train_dist: Dict with class counts for train set
            test_dist: Dict with class counts for test set
            classes: List of class names
            canvas_frame: Tkinter frame to draw chart in
        """
        try:
            classes = classes or list(train_dist.keys())
            train_vals = [train_dist.get(c, 0) for c in classes]
            test_vals = [test_dist.get(c, 0) for c in classes]
            
            # Create figure
            self.figure = Figure(figsize=(10, 5), dpi=100)
            ax = self.figure.add_subplot(111)
            
            # Set up bar positions
            x = np.arange(len(classes))
            width = 0.35
            
            # Create bars
            bars1 = ax.bar(x - width/2, train_vals, width, label='Train Set', color='#3498db', alpha=0.8, edgecolor='black')
            bars2 = ax.bar(x + width/2, test_vals, width, label='Test Set', color='#e74c3c', alpha=0.8, edgecolor='black')
            
            # Add value labels
            for bars in [bars1, bars2]:
                for bar in bars:
                    height = bar.get_height()
                    ax.text(bar.get_x() + bar.get_width()/2., height,
                           f'{int(height)}',
                           ha='center', va='bottom', fontsize=9)
            
            ax.set_ylabel('Number of Samples', fontsize=11, fontweight='bold')
            ax.set_xlabel('Sentiment Class', fontsize=11, fontweight='bold')
            ax.set_title('Train vs Test Distribution', fontsize=13, fontweight='bold', pad=15)
            ax.set_xticks(x)
            ax.set_xticklabels(classes)
            ax.legend(loc='upper right', fontsize=10)
            ax.grid(axis='y', alpha=0.3, linestyle='--')
            
            self.figure.tight_layout()
            
            if canvas_frame:
                self._draw_on_canvas(canvas_frame)
            
            return self.figure
        
        except Exception as e:
            messagebox.showerror("Error", f"Failed to plot distribution: {str(e)}")
    
    def plot_test_predictions_distribution(self, predictions_dict, canvas_frame=None):
        """
        Plot distribution of predictions on test set.
        
        Args:
            predictions_dict: Dict with predicted class counts
            canvas_frame: Tkinter frame to draw chart in
        """
        try:
            classes = list(predictions_dict.keys())
            values = list(predictions_dict.values())
            
            # Create figure
            self.figure = Figure(figsize=(8, 5), dpi=100)
            ax = self.figure.add_subplot(111)
            
            # Create pie chart
            colors = ['#FF6B6B', '#4ECDC4', '#45B7D1']
            explode = (0.05, 0.05, 0.05)
            
            wedges, texts, autotexts = ax.pie(values, labels=classes, autopct='%1.1f%%',
                                               colors=colors, explode=explode,
                                               startangle=90, textprops={'fontsize': 10})
            
            # Make percentage text bold
            for autotext in autotexts:
                autotext.set_color('white')
                autotext.set_fontweight('bold')
                autotext.set_fontsize(11)
            
            ax.set_title('Test Predictions Distribution', fontsize=13, fontweight='bold', pad=15)
            
            self.figure.tight_layout()
            
            if canvas_frame:
                self._draw_on_canvas(canvas_frame)
            
            return self.figure
        
        except Exception as e:
            messagebox.showerror("Error", f"Failed to plot predictions distribution: {str(e)}")
    
    def _draw_on_canvas(self, canvas_frame):
        """Draw figure on tkinter canvas"""
        # Clear previous widgets
        for widget in canvas_frame.winfo_children():
            widget.destroy()
        
        # Create new canvas
        chart_canvas = FigureCanvasTkAgg(self.figure, master=canvas_frame)
        chart_canvas.draw()
        chart_canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)
