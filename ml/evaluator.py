"""
Model Evaluator

Comprehensive model evaluation with confusion matrix, per-class metrics,
and confidence analysis.
"""

from sklearn.metrics import confusion_matrix, classification_report
import numpy as np
import pandas as pd


class ModelEvaluator:
    """
    Evaluator for trained sentiment classification model.
    
    Parameters:
    -----------
    trainer : ModelTrainer
        Trained model trainer instance
    """
    
    def __init__(self, trainer):
        if not trainer.is_trained:
            raise ValueError("Trainer model not trained.")
        
        self.trainer = trainer
        self.metrics = None
    
    def evaluate_on_test_set(self):
        """
        Evaluate model on test set.
        
        Returns:
        --------
        self : ModelEvaluator
        """
        if self.trainer.X_test is None:
            raise ValueError("Test data not available.")
        
        self.metrics = self.trainer.evaluate()
        return self
    
    def get_confusion_matrix(self):
        """
        Get confusion matrix as numpy array.
        
        Returns:
        --------
        cm : array
            Confusion matrix
        """
        if self.metrics is None:
            raise ValueError("Must evaluate first. Run evaluate_on_test_set()")
        
        return np.array(self.metrics['confusion_matrix'])
    
    def get_confusion_matrix_df(self):
        """
        Get confusion matrix as labeled DataFrame.
        
        Returns:
        --------
        cm_df : DataFrame
            Labeled confusion matrix
        """
        cm = self.get_confusion_matrix()
        labels = list(self.trainer.get_label_mapping().values())
        
        return pd.DataFrame(cm, index=labels, columns=labels)
    
    def get_metric_summary(self):
        """
        Get summary of key metrics.
        
        Returns:
        --------
        summary : dict
            Key metrics (accuracy, precision_macro, recall_macro, f1_macro)
        """
        if self.metrics is None:
            raise ValueError("Must evaluate first. Run evaluate_on_test_set()")
        
        return {
            'accuracy': self.metrics['accuracy'],
            'precision_macro': self.metrics['precision_macro'],
            'recall_macro': self.metrics['recall_macro'],
            'f1_macro': self.metrics['f1_macro']
        }
    
    def get_detailed_report(self):
        """
        Get detailed evaluation report as string.
        
        Returns:
        --------
        report : str
            Formatted detailed report
        """
        if self.metrics is None:
            raise ValueError("Must evaluate first. Run evaluate_on_test_set()")
        
        report = ""
        report += f"Overall Accuracy: {self.metrics['accuracy']:.4f}\n\n"
        report += f"Macro-averaged Metrics:\n"
        report += f"  Precision: {self.metrics['precision_macro']:.4f}\n"
        report += f"  Recall: {self.metrics['recall_macro']:.4f}\n"
        report += f"  F1-Score: {self.metrics['f1_macro']:.4f}\n\n"
        
        report += "Per-class Metrics:\n"
        for label in self.trainer.get_label_mapping().values():
            if label in self.metrics['precision']:
                report += f"  {label.upper()}:\n"
                report += f"    Precision: {self.metrics['precision'][label]:.4f}\n"
                report += f"    Recall: {self.metrics['recall'][label]:.4f}\n"
                report += f"    F1-Score: {self.metrics['f1'][label]:.4f}\n"
        
        report += "\nConfusion Matrix:\n"
        report += self.get_confusion_matrix_df().to_string()
        
        return report
    
    def get_classification_report(self):
        """
        Get sklearn-style classification report.
        
        Returns:
        --------
        report : str
            Formatted classification report
        """
        if self.metrics is None:
            raise ValueError("Must evaluate first. Run evaluate_on_test_set()")
        
        return self.metrics['classification_report']
    
    def get_statistics(self):
        """
        Get comprehensive statistics.
        
        Returns:
        --------
        stats : dict
            Comprehensive statistics including:
            - overall: dict with accuracy, metrics, test_size
            - per_class: dict with per-label metrics
            - confusion_matrix: 2D list
            - predictions_total: int
            - correct_predictions: int
        """
        if self.metrics is None:
            raise ValueError("Must evaluate first. Run evaluate_on_test_set()")
        
        cm = np.array(self.metrics['confusion_matrix'])
        
        stats = {
            'overall': {
                'accuracy': self.metrics['accuracy'],
                'precision_macro': self.metrics['precision_macro'],
                'recall_macro': self.metrics['recall_macro'],
                'f1_macro': self.metrics['f1_macro'],
                'test_size': len(self.metrics['y_test'])
            },
            'per_class': {},
            'confusion_matrix': cm.tolist(),
            'predictions_total': len(self.metrics['y_test']),
            'correct_predictions': int(np.sum(np.diag(cm)))
        }
        
        # Per-class stats
        label_order = list(self.trainer.get_label_mapping().values())
        for label in label_order:
            if label in self.metrics['precision']:
                stats['per_class'][label] = {
                    'precision': self.metrics['precision'][label],
                    'recall': self.metrics['recall'][label],
                    'f1': self.metrics['f1'][label],
                    'support': int(np.sum(cm[label_order.index(label)]))
                }
        
        return stats
    
    def find_misclassified(self, max_results=10):
        """
        Find misclassified examples.
        
        Parameters:
        -----------
        max_results : int
            Maximum misclassified examples to return
        
        Returns:
        --------
        misclassified : list of dict
            Misclassified examples with probabilities
        """
        if self.metrics is None:
            raise ValueError("Must evaluate first. Run evaluate_on_test_set()")
        
        y_test = self.metrics['y_test']
        y_pred = self.metrics['y_pred']
        y_proba = self.metrics['y_proba']
        
        # Find indices where prediction != true label
        misclassified_indices = np.where(y_test != y_pred)[0]
        
        label_mapping = self.trainer.get_label_mapping()
        misclassified = []
        
        for idx in misclassified_indices[:max_results]:
            true_label = label_mapping[y_test[idx]]
            pred_label = label_mapping[y_pred[idx]]
            proba = {label_mapping[i]: y_proba[idx, i] for i in range(len(y_proba[idx]))}
            
            misclassified.append({
                'true_label': true_label,
                'predicted_label': pred_label,
                'confidence': np.max(y_proba[idx]),
                'probabilities': proba,
                'text_index': idx
            })
        
        return misclassified
    
    def get_confidence_distribution(self):
        """
        Get confidence score distribution by class.
        
        Returns:
        --------
        distribution : dict
            {label: list of confidence scores}
        """
        if self.metrics is None:
            raise ValueError("Must evaluate first. Run evaluate_on_test_set()")
        
        y_pred = self.metrics['y_pred']
        y_proba = self.metrics['y_proba']
        
        label_mapping = self.trainer.get_label_mapping()
        distribution = {label: [] for label in label_mapping.values()}
        
        for pred_idx, proba in zip(y_pred, y_proba):
            pred_label = label_mapping[pred_idx]
            confidence = np.max(proba)
            distribution[pred_label].append(confidence)
        
        return distribution
