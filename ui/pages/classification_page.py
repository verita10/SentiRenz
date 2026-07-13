"""
Classification page - sentiment classification using AI model
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
from core.state_manager import StateManager
from ml.classification_service import run_classification_workflow
from ui.styles import colors, fonts
from ui.components.scrollable_frame import ScrollableFrame
from config import strings_id as strings
from ui.components.table_widget import TableWidget


class ClassificationPage(tk.Frame):
    """Page for sentiment classification"""
    
    def __init__(self, parent, **kwargs):
        super().__init__(parent, bg=colors.BG_MAIN, **kwargs)
        self.state_manager = StateManager()
        self.trainer = None
        self.tfidf_engine = None
        self.classification_running = False
        self._create_widgets()
    
    def _create_widgets(self) -> None:
        """Create classification page widgets"""
        # Create scrollable container
        scroll_container = ScrollableFrame(self, bg=colors.BG_MAIN)
        scroll_container.pack(fill=tk.BOTH, expand=True)
        
        # Main container inside scrollable frame
        main_container = scroll_container.get_inner_frame()
        
        # Title
        title = tk.Label(
            main_container,
            text=strings.CLASSIFICATION_TITLE,
            font=fonts.get_heading_font(),
            bg=colors.BG_MAIN,
            fg=colors.TEXT_PRIMARY,
            padx=15
        )
        title.pack(anchor=tk.W, pady=(10, 5))
        
        # Description
        description = tk.Label(
            main_container,
            text=strings.CLASSIFICATION_DESC_FULL,
            font=fonts.get_small_font(),
            bg=colors.BG_MAIN,
            fg=colors.TEXT_SECONDARY,
            wraplength=700,
            justify=tk.LEFT,
            padx=15
        )
        description.pack(anchor=tk.W, pady=(0, 15))
        
        # Status label
        self.status_label = tk.Label(
            main_container,
            text=strings.CLASSIFICATION_WAITING,
            font=fonts.get_normal_font(),
            bg=colors.BG_MAIN,
            fg=colors.TEXT_SECONDARY,
            padx=15
        )
        self.status_label.pack(anchor=tk.W, pady=(0, 15))
        
        # Control buttons frame
        button_frame = tk.Frame(main_container, bg=colors.BG_MAIN)
        button_frame.pack(fill=tk.X, padx=15, pady=(0, 15))
        
        # Train and classify button
        self.classify_btn = tk.Button(
            button_frame,
            text=strings.CLASSIFICATION_TRAIN_BUTTON,
            command=self._on_classify,
            bg=colors.SUCCESS_GREEN,
            fg=colors.BUTTON_TEXT,
            font=fonts.get_normal_font(),
            padx=20,
            pady=10,
            relief=tk.RAISED,
            bd=1,
            state=tk.DISABLED
        )
        self.classify_btn.pack(side=tk.LEFT, padx=(0, 10))
        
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
        
        # Notebook for results tabs
        self.notebook = ttk.Notebook(main_container)
        self.notebook.pack(fill=tk.BOTH, expand=True, padx=15, pady=(0, 15))
        
        # Tab 1: Model Performance
        self.performance_frame = tk.Frame(self.notebook, bg=colors.WHITE)
        self.notebook.add(self.performance_frame, text=strings.TAB_PERFORMANCE)
        self._create_performance_tab()
        
        # Tab 2: Predictions
        self.predictions_frame = tk.Frame(self.notebook, bg=colors.WHITE)
        self.notebook.add(self.predictions_frame, text=strings.TAB_PREDICTIONS)
        self._create_predictions_tab()
    
    def _create_performance_tab(self) -> None:
        """Create model performance metrics tab"""
        # Scrollable frame for metrics
        scroll_metrics = ScrollableFrame(self.performance_frame, bg=colors.WHITE)
        scroll_metrics.pack(fill=tk.BOTH, expand=True)
        
        metrics_inner = scroll_metrics.get_inner_frame()
        
        # Title
        title = tk.Label(
            metrics_inner,
            text=strings.CLASSIFICATION_MODEL_METRICS,
            font=fonts.get_heading_font(),
            bg=colors.WHITE,
            fg=colors.TEXT_PRIMARY,
            padx=10
        )
        title.pack(anchor=tk.W, pady=(10, 10))
        
        # Metrics text
        self.metrics_text = tk.Text(
            metrics_inner,
            height=20,
            width=80,
            font=fonts.get_small_font(),
            bg=colors.WHITE,
            fg=colors.TEXT_PRIMARY,
            relief=tk.SUNKEN,
            bd=1,
            state=tk.DISABLED
        )
        self.metrics_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def _create_predictions_tab(self) -> None:
        """Create classification results tab"""
        # Create scrollable container
        scroll_container = ScrollableFrame(self.predictions_frame, bg=colors.WHITE)
        scroll_container.pack(fill=tk.BOTH, expand=True)
        
        inner_frame = scroll_container.get_inner_frame()
        
        # Title
        title = tk.Label(
            inner_frame,
            text=strings.CLASSIFICATION_TITLE_RESULTS,
            font=fonts.get_heading_font(),
            bg=colors.WHITE,
            fg=colors.TEXT_PRIMARY,
            padx=10,
            pady=10
        )
        title.pack(anchor=tk.W)
        
        # Summary statistics
        stats_frame = tk.Frame(inner_frame, bg='#f0f0f0', relief=tk.SUNKEN, bd=1)
        stats_frame.pack(fill=tk.X, padx=10, pady=10)
        
        self.stats_label = tk.Label(
            stats_frame,
            text="",
            font=fonts.get_normal_font(),
            bg='#f0f0f0',
            fg=colors.TEXT_PRIMARY,
            justify=tk.LEFT,
            padx=10,
            pady=10
        )
        self.stats_label.pack(anchor=tk.W)
        
        # Predictions table
        self.predictions_table = TableWidget(
            inner_frame,
            columns=["Original Text", "Prediction", "Confidence"],
            column_widths={"Original Text": 400, "Prediction": 120, "Confidence": 120}
        )
        self.predictions_table.pack(fill=tk.BOTH, expand=True, padx=10, pady=(0, 10))
    
    def _check_dataset_ready(self) -> bool:
        """Check if processed dataset is available"""
        processed_df = self.state_manager.get_state('processed_dataset')
        return processed_df is not None
    
    def _on_classify(self) -> None:
        """Start classification process"""
        if self.classification_running:
            messagebox.showwarning("In Progress", "Classification already running...")
            return
        
        if not self._check_dataset_ready():
            messagebox.showwarning(
                "No Dataset",
                "Please preprocess a dataset first before classification."
            )
            return
        
        # Disable button
        self.classify_btn.config(state=tk.DISABLED)
        self.classification_running = True
        self.status_label.config(text=strings.CLASSIFICATION_TRAINING_STATUS)
        
        # Run in background thread
        thread = threading.Thread(target=self._classify_task)
        thread.daemon = True
        thread.start()
    
    def _classify_task(self) -> None:
        """Background task for classification"""
        try:
            # Get data from state
            processed_df = self.state_manager.get_state('processed_dataset')
            dataset_info = self.state_manager.get_state('dataset_info')

            result = run_classification_workflow(processed_df, dataset_info)
            self.trainer = result.trainer
            self.tfidf_engine = result.tfidf_engine

            # Save to state
            self.state_manager.update_state({
                'model': result.trainer,
                'trainer': result.trainer,
                'tfidf_vectorizer': result.tfidf_engine,
                'predictions': result.predictions,
                'probabilities': result.probabilities,
                'predictions_df': result.predictions_df,
                'metrics': result.metrics
            })

            # FIX: Pass predictions_df which has correct text-prediction mapping
            self.after(
                0,
                self._on_classification_complete,
                result.metrics,
                result.predictions_df  # Pass predictions_df instead of individual values
            )

        except Exception as e:
            self.after(0, self._on_classification_error, str(e))

    def _on_classification_complete(self, metrics, predictions_df) -> None:
        """Update classification UI after background processing finishes"""
        self._update_metrics(metrics)
        self._update_predictions(predictions_df)

        self.status_label.config(
            text=f"Classification Complete - Accuracy: {metrics['accuracy']:.2%}",
            fg=colors.SUCCESS_GREEN
        )
        self.classify_btn.config(state=tk.NORMAL)
        self.classification_running = False

    def _on_classification_error(self, error_msg: str) -> None:
        """Show classification errors on the Tk main thread"""
        self.status_label.config(
            text=f"✗ Error: {error_msg}",
            fg=colors.ERROR_RED
        )
        self.classify_btn.config(state=tk.NORMAL)
        self.classification_running = False
        messagebox.showerror("Classification Error", f"Error during classification:\n{error_msg}")
    
    def _update_metrics(self, metrics) -> None:
        """Update metrics display"""
        metrics_text = self.trainer.get_metrics_summary()
        
        self.metrics_text.config(state=tk.NORMAL)
        self.metrics_text.delete('1.0', tk.END)
        self.metrics_text.insert('1.0', metrics_text)
        self.metrics_text.config(state=tk.DISABLED)
    
    def _update_predictions(self, predictions_df) -> None:
        """
        Update predictions table with summary statistics.

        FIX: Use predictions_df directly which has correct text-prediction mapping.
        predictions_df contains: text, preprocessed_text, actual_label, prediction,
        confidence, prob_negatif, prob_netral, prob_positif

        Parameters:
        -----------
        predictions_df : DataFrame
            Predictions DataFrame with correct text-prediction mapping
        """
        try:
            import pandas as pd

            # Calculate summary statistics from predictions
            prediction_counts = predictions_df['prediction'].value_counts().to_dict()

            positif_count = int(prediction_counts.get('positif', 0))
            negatif_count = int(prediction_counts.get('negatif', 0))
            netral_count = int(prediction_counts.get('netral', 0))
            total_count = len(predictions_df)

            # Update statistics label
            stats_text = (
                f"Ringkasan Klasifikasi (Total: {total_count} ulasan)\n"
                f"Positif: {positif_count} ({positif_count/total_count*100:.1f}%)\n"
                f"Negatif: {negatif_count} ({negatif_count/total_count*100:.1f}%)\n"
                f"Netral: {netral_count} ({netral_count/total_count*100:.1f}%)"
            )
            self.stats_label.config(text=stats_text)

            # Prepare data for table using predictions_df directly
            # predictions_df has correct mapping: text <-> prediction <-> confidence
            display_df = predictions_df.head(50).copy()

            # Format confidence as percentage
            display_df['Confidence'] = display_df['confidence'].apply(lambda x: f"{float(x):.1%}")

            # Rename columns for display
            table_df = pd.DataFrame({
                'Original Text': display_df['text'].values,
                'Prediction': display_df['prediction'].values,
                'Confidence': display_df['Confidence'].values
            })

            self.predictions_table.display_dataframe(table_df)

        except Exception as e:
            import traceback
            error_msg = f"Error updating predictions: {e}\n{traceback.format_exc()}"
            self.stats_label.config(text=f"Error updating predictions: {e}")
    
    def _on_clear_results(self) -> None:
        """Clear classification results"""
        self.state_manager.reset_model()
        self.trainer = None
        self.tfidf_engine = None
        
        self.metrics_text.config(state=tk.NORMAL)
        self.metrics_text.delete('1.0', tk.END)
        self.metrics_text.config(state=tk.DISABLED)
        
        self.predictions_table.clear()
        self.stats_label.config(text="")
        self.status_label.config(text=strings.CLASSIFICATION_RESULTS_CLEARED, fg=colors.TEXT_SECONDARY)
    
    def update_page(self) -> None:
        """Update page when dataset is loaded"""
        if self._check_dataset_ready():
            self.classify_btn.config(state=tk.NORMAL)
            self.status_label.config(
                text=strings.CLASSIFICATION_DATASET_READY,
                fg=colors.SUCCESS_GREEN
            )
        else:
            self.classify_btn.config(state=tk.DISABLED)
            self.status_label.config(
                text=strings.CLASSIFICATION_NO_DATASET,
                fg=colors.ERROR_RED
            )
    
    def refresh(self) -> None:
        """Refresh page"""
        self.update_page()
