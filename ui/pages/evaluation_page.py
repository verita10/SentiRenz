"""
Evaluation Page - Model performance evaluation with metrics, confusion matrix, and distributions
"""

import tkinter as tk
from tkinter import messagebox, ttk
import threading
import pandas as pd
import numpy as np

from ui.styles import colors, fonts
from ui.components.scrollable_frame import ScrollableFrame
from core.state_manager import StateManager
from ml.evaluator import ModelEvaluator
from visualization.confusion_matrix_chart import ConfusionMatrixChart
from visualization.evaluation_chart import MetricsChart, DistributionChart
from config import strings_id as strings


class EvaluationPage(tk.Frame):
    """Page for model evaluation and performance metrics"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg=colors.BG_MAIN, **kwargs)
        self.state_manager = StateManager()
        self.evaluator = None
        self.metrics = {}
        self._is_evaluating = False
        self._evaluation_thread = None
        self.status_label = None  # Will be created in _create_widgets
        
        self._create_widgets()
    
    def _create_widgets(self) -> None:
        """Create evaluation page widgets"""
        # Create main container with title and status
        title_frame = tk.Frame(self, bg=colors.BG_MAIN)
        title_frame.pack(fill=tk.X, padx=10, pady=10)
        
        # Title
        title = tk.Label(
            title_frame,
            text=strings.EVALUATION_TITLE,
            font=fonts.get_heading_font(),
            bg=colors.BG_MAIN,
            fg=colors.TEXT_PRIMARY
        )
        title.pack(anchor=tk.W)
        
        # Status label (accessible from all tabs)
        self.status_label = tk.Label(
            title_frame,
            text=strings.EVALUATION_NO_MODEL,
            font=fonts.get_normal_font(),
            bg=colors.BG_MAIN,
            fg=colors.WARNING
        )
        self.status_label.pack(anchor=tk.W, pady=(5, 0))
        
        # Create notebook for tabs
        notebook = ttk.Notebook(self)
        notebook.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Tab 1: Metrics
        self.metrics_tab = ttk.Frame(notebook)
        notebook.add(self.metrics_tab, text=strings.TAB_METRICS)
        self._create_metrics_tab()
        
        # Tab 2: Confusion Matrix
        self.cm_tab = ttk.Frame(notebook)
        notebook.add(self.cm_tab, text=strings.TAB_CONFUSION)
        self._create_cm_tab()
        
        # Tab 3: Class Distribution
        self.dist_tab = ttk.Frame(notebook)
        notebook.add(self.dist_tab, text=strings.TAB_DISTRIBUTION)
        self._create_dist_tab()
        
        # Tab 4: Detailed Report
        self.report_tab = ttk.Frame(notebook)
        notebook.add(self.report_tab, text=strings.TAB_REPORT)
        self._create_report_tab()
    
    def _create_metrics_tab(self) -> None:
        """Create performance metrics tab"""
        frame = ScrollableFrame(self.metrics_tab, bg=colors.BG_MAIN)
        frame.pack(fill=tk.BOTH, expand=True)
        
        container = frame.get_inner_frame()
        
        # Metrics display frame
        self.metrics_frame = tk.Frame(container, bg=colors.BG_SECONDARY, relief=tk.RAISED, bd=1)
        self.metrics_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        
        # Metrics chart frame
        self.chart_frame = tk.Frame(container, bg='white', height=300)
        self.chart_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        self.chart_frame.pack_propagate(False)
    
    def _create_cm_tab(self) -> None:
        """Create confusion matrix tab"""
        frame = ScrollableFrame(self.cm_tab, bg=colors.BG_MAIN)
        frame.pack(fill=tk.BOTH, expand=True)
        
        container = frame.get_inner_frame()
        
        # Description
        desc = tk.Label(
            container,
            text=strings.CHART_TITLE_CONFUSION + " - " + "Menunjukkan kelas yang diprediksi vs kelas sebenarnya",
            font=fonts.get_normal_font(),
            bg=colors.BG_MAIN,
            fg=colors.TEXT_SECONDARY
        )
        desc.pack(anchor=tk.W, pady=5)
        
        # Confusion matrix chart frame
        self.cm_chart_frame = tk.Frame(container, bg='white', height=400)
        self.cm_chart_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        self.cm_chart_frame.pack_propagate(False)
    
    def _create_dist_tab(self) -> None:
        """Create class distribution tab"""
        frame = ScrollableFrame(self.dist_tab, bg=colors.BG_MAIN)
        frame.pack(fill=tk.BOTH, expand=True)
        
        container = frame.get_inner_frame()
        
        # Description
        desc = tk.Label(
            container,
            text=strings.CHART_TITLE_DISTRIBUTION + " - " + "Menunjukkan bagaimana kelas sentimen terdistribusi",
            font=fonts.get_normal_font(),
            bg=colors.BG_MAIN,
            fg=colors.TEXT_SECONDARY
        )
        desc.pack(anchor=tk.W, pady=5)
        
        # Distribution chart frame
        self.dist_chart_frame = tk.Frame(container, bg='white', height=350)
        self.dist_chart_frame.pack(fill=tk.BOTH, expand=True, pady=10)
        self.dist_chart_frame.pack_propagate(False)
    
    def _create_report_tab(self) -> None:
        """Create detailed report tab with proper scrolling"""
        # Use grid layout for proper expansion
        self.report_tab.grid_rowconfigure(0, weight=1)
        self.report_tab.grid_columnconfigure(0, weight=1)
        
        frame = ScrollableFrame(self.report_tab, bg=colors.BG_MAIN)
        frame.grid(row=0, column=0, sticky="nsew")
        
        container = frame.get_inner_frame()
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)
        
        # Report text widget with proper sizing
        self.report_text = tk.Text(
            container,
            height=35,
            font=('Courier', 9),
            bg='white',
            fg='black',
            relief=tk.SUNKEN,
            bd=1,
            wrap=tk.WORD
        )
        self.report_text.grid(row=0, column=0, sticky="nsew", pady=10, padx=10)
        self.report_text.config(state=tk.DISABLED)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(container, command=self.report_text.yview)
        scrollbar.grid(row=0, column=1, sticky="ns", pady=10, padx=(0, 10))
        self.report_text.config(yscrollcommand=scrollbar.set)
    
    def update_page(self) -> None:
        """Update evaluation page when navigated to"""
        # Check if classification results are available
        trainer = self.state_manager.get_state('trainer')
        
        if trainer is None:
            self.status_label.config(
                text=strings.EVALUATION_NO_MODEL,
                fg=colors.WARNING
            )
            return

        stored_metrics = self.state_manager.get_state('metrics', {})
        if self._has_complete_metrics(stored_metrics):
            try:
                self.evaluator = self._create_evaluator_from_metrics(trainer, stored_metrics)
                self.metrics = stored_metrics
                self._update_all_displays()
                return
            except Exception as e:
                self.status_label.config(
                    text=f"❌ Gagal memuat metrics tersimpan: {str(e)}",
                    fg=colors.ERROR
                )
                return

        if self._is_evaluating:
            self.status_label.config(
                text="⏳ Evaluasi model sedang berjalan...",
                fg=colors.TEXT_SECONDARY
            )
            return
        
        self.status_label.config(
            text="⏳ Sedang memuat evaluasi model...",
            fg=colors.TEXT_SECONDARY
        )
        self._is_evaluating = True
        self._evaluation_thread = threading.Thread(target=self._perform_evaluation, daemon=True)
        self._evaluation_thread.start()

    def _has_complete_metrics(self, metrics) -> bool:
        """Return True when stored metrics can drive all evaluation tabs."""
        if not isinstance(metrics, dict):
            return False

        required_keys = {
            'accuracy',
            'precision_macro',
            'recall_macro',
            'f1_macro',
            'confusion_matrix',
            'classification_report',
        }
        return all(key in metrics for key in required_keys)

    def _create_evaluator_from_metrics(self, trainer, metrics):
        """Create an evaluator wrapper using existing metrics without recomputing."""
        evaluator = ModelEvaluator(trainer)
        evaluator.metrics = metrics
        return evaluator

    def _update_all_displays(self) -> None:
        """Refresh all evaluation tabs from current metrics/evaluator."""
        self._update_metrics_display()
        self._update_confusion_matrix()
        self._update_distribution()
        self._update_report()
    
    def _perform_evaluation(self) -> None:
        """Perform model evaluation"""
        try:
            trainer = self.state_manager.get_state('trainer')
            
            if trainer is None:
                self.after(0, self._on_evaluation_error, strings.EVALUATION_NO_MODEL, colors.WARNING)
                return

            stored_metrics = self.state_manager.get_state('metrics', {})
            if self._has_complete_metrics(stored_metrics):
                evaluator = self._create_evaluator_from_metrics(trainer, stored_metrics)
                self.after(0, self._on_evaluation_complete, evaluator, stored_metrics)
                return
            
            # Create evaluator
            try:
                evaluator = ModelEvaluator(trainer)
            except Exception as e:
                error_msg = f"Gagal membuat evaluator: {str(e)}"
                self.after(0, self._on_evaluation_error, f"❌ {error_msg}", colors.ERROR)
                return
            
            # Evaluate
            try:
                evaluator.evaluate_on_test_set()
            except Exception as e:
                error_msg = f"Gagal evaluasi: {str(e)}"
                self.after(0, self._on_evaluation_error, f"❌ {error_msg}", colors.ERROR)
                return
            
            metrics = evaluator.metrics
            self.after(0, self._on_evaluation_complete, evaluator, metrics)
        
        except Exception as e:
            error_msg = f"Unexpected error: {str(e)}"
            self.after(0, self._on_evaluation_error, f"❌ {error_msg}", colors.ERROR)

    def _on_evaluation_complete(self, evaluator, metrics) -> None:
        """Update evaluation UI after background evaluation completes."""
        self.evaluator = evaluator
        self.metrics = metrics
        if self._has_complete_metrics(metrics):
            self.state_manager.set_state('metrics', metrics)
            self.state_manager.set_state('confusion_matrix', metrics.get('confusion_matrix'))
        self._is_evaluating = False
        self._evaluation_thread = None
        self._update_all_displays()

    def _on_evaluation_error(self, message: str, color: str) -> None:
        """Show evaluation error and release running guard."""
        self._is_evaluating = False
        self._evaluation_thread = None
        self.status_label.config(text=message, fg=color)
    
    def _update_metrics_display(self) -> None:
        """Update metrics display"""
        try:
            # Clear previous widgets
            for widget in self.metrics_frame.winfo_children():
                widget.destroy()
            
            # Create metric cards
            metric_data = [
                (strings.METRIC_ACCURACY, self.metrics.get('accuracy', 0), "#3498db"),
                (strings.METRIC_PRECISION, self.metrics.get('precision_macro', 0), "#2ecc71"),
                (strings.METRIC_RECALL, self.metrics.get('recall_macro', 0), "#f39c12"),
                (strings.METRIC_F1, self.metrics.get('f1_macro', 0), "#e74c3c")
            ]
            
            cards_frame = tk.Frame(self.metrics_frame, bg=colors.BG_SECONDARY)
            cards_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
            
            for label, value, color in metric_data:
                self._create_metric_card(cards_frame, label, value, color)
            
            # Create metrics chart
            metrics_chart = MetricsChart(self.metrics_frame)
            metrics_chart.plot_metrics(self.metrics, self.chart_frame)
            
            self.status_label.config(
                text=strings.EVALUATION_COMPLETE,
                fg=colors.SUCCESS
            )
        
        except Exception as e:
            messagebox.showerror(strings.ERROR, str(e))
    
    def _create_metric_card(self, parent, label: str, value: float, color: str) -> None:
        """Create a metric card widget"""
        card = tk.Frame(parent, bg=color, relief=tk.RAISED, bd=2)
        card.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5, pady=5)
        
        # Label
        label_widget = tk.Label(
            card,
            text=label,
            font=fonts.get_normal_font(),
            bg=color,
            fg='white'
        )
        label_widget.pack(pady=5)
        
        # Value
        value_widget = tk.Label(
            card,
            text=f"{value:.4f}",
            font=('Arial', 18, 'bold'),
            bg=color,
            fg='white'
        )
        value_widget.pack(pady=10)
        
        # Percentage
        pct_widget = tk.Label(
            card,
            text=f"{value*100:.2f}%",
            font=('Arial', 12),
            bg=color,
            fg='white'
        )
        pct_widget.pack(pady=5)
    
    def _update_confusion_matrix(self) -> None:
        """Update confusion matrix visualization"""
        try:
            # Clear frame
            for widget in self.cm_chart_frame.winfo_children():
                widget.destroy()
            
            cm_df = self.evaluator.get_confusion_matrix_df()
            label_order = list(self.state_manager.get_state('trainer').get_label_mapping().values())
            
            # Create chart
            chart = ConfusionMatrixChart(self.cm_chart_frame)
            chart.plot(cm_df, label_order)
        
        except Exception as e:
            label = tk.Label(
                self.cm_chart_frame,
                text=f"Error: {str(e)}",
                bg='white',
                fg='red'
            )
            label.pack()
    
    def _update_distribution(self) -> None:
        """Update class distribution visualization"""
        try:
            # Clear frame
            for widget in self.dist_chart_frame.winfo_children():
                widget.destroy()
            
            trainer = self.state_manager.get_state('trainer')
            
            if trainer is None:
                label = tk.Label(
                    self.dist_chart_frame,
                    text="Trainer data not available",
                    bg='white',
                    fg='orange'
                )
                label.pack()
                return
            
            # Get distribution data
            y_train = trainer.y_train
            y_test = trainer.y_test
            
            if y_train is None or y_test is None:
                label = tk.Label(
                    self.dist_chart_frame,
                    text="Train/Test data not available",
                    bg='white',
                    fg='orange'
                )
                label.pack()
                return
            
            # Count classes
            label_names = trainer.get_label_mapping()
            label_order = list(label_names.keys())
            
            train_dist = {}
            test_dist = {}
            
            for label in label_order:
                label_name = label_names.get(label, str(label))
                train_dist[label_name] = int(np.sum(y_train == label))
                test_dist[label_name] = int(np.sum(y_test == label))
            
            # Create chart
            chart = DistributionChart(self.dist_chart_frame)
            chart.plot_train_test_distribution(
                train_dist,
                test_dist,
                list(train_dist.keys()),
                self.dist_chart_frame
            )
        
        except Exception as e:
            label = tk.Label(
                self.dist_chart_frame,
                text=f"Error: {str(e)}",
                bg='white',
                fg='red'
            )
            label.pack()
    
    def _update_report(self) -> None:
        """Update detailed report"""
        try:
            # Get metrics
            metrics = self.metrics
            
            if not metrics:
                report = "Metrics tidak tersedia"
            else:
                # Build report manually
                accuracy = metrics.get('accuracy', 0)
                precision_macro = metrics.get('precision_macro', 0)
                recall_macro = metrics.get('recall_macro', 0)
                f1_macro = metrics.get('f1_macro', 0)
                
                classification_report = metrics.get('classification_report', '')
                
                report = f"""LAPORAN EVALUASI MODEL SENTIMEN
==============================================

METRIK KESELURUHAN (MACRO-AVERAGE):
-----------------------------------
• Akurasi (Accuracy): {accuracy:.4f} ({accuracy*100:.2f}%)
• Presisi (Precision): {precision_macro:.4f}
• Recall: {recall_macro:.4f}
• F1-Score: {f1_macro:.4f}

LAPORAN KLASIFIKASI PER-KELAS:
------------------------------
{classification_report}

KESIMPULAN:
-----------
Model mencapai akurasi {accuracy*100:.2f}% pada data testing.
Metrik menunjukkan performa yang {'baik' if accuracy > 0.7 else 'cukup' if accuracy > 0.5 else 'perlu peningkatan'}.
"""
            
            self.report_text.config(state=tk.NORMAL)
            self.report_text.delete(1.0, tk.END)
            self.report_text.insert(tk.END, report)
            self.report_text.config(state=tk.DISABLED)
        
        except Exception as e:
            error_msg = f"Error displaying report: {str(e)}"
            self.report_text.config(state=tk.NORMAL)
            self.report_text.delete(1.0, tk.END)
            self.report_text.insert(tk.END, error_msg)
            self.report_text.config(state=tk.DISABLED)
