"""
Sentiment Predictor

Handles single text, batch, and DataFrame predictions with confidence scores
and probability distributions.
"""

from preprocessing.preprocessing_pipeline import preprocess_text
from ml.trainer import ModelTrainer
from ml.tfidf_engine import TfidfEngine
import pandas as pd
import numpy as np
from collections import Counter


class Predictor:
    """
    Predictor for sentiment classification on texts.
    
    Parameters:
    -----------
    trainer : ModelTrainer
        Trained model trainer instance
    vectorizer : TfidfEngine
        Fitted TF-IDF vectorizer
    """
    
    def __init__(self, trainer, vectorizer):
        if not trainer.is_trained:
            raise ValueError("Trainer model not trained.")
        if not vectorizer.is_fitted:
            raise ValueError("Vectorizer not fitted.")
        
        self.trainer = trainer
        self.vectorizer = vectorizer

    def _get_label_order(self):
        """Return label order aligned with LabelEncoder classes."""
        label_mapping = self.trainer.get_label_mapping()
        return list(label_mapping.values())
    
    def predict_text(self, text):
        """
        Predict sentiment for a single raw text.
        
        Parameters:
        -----------
        text : str
            Raw text to predict
        
        Returns:
        --------
        result : dict
            Prediction result with keys:
            - original_text: str
            - preprocessed_text: str
            - prediction: str (positif/negatif/netral)
            - prediction_encoded: int
            - confidence: float
            - probabilities: dict (label -> prob)
            - top_probability: float
            - all_probabilities_sorted: list of (label, prob) tuples
        """
        # Preprocess (returns dict with 'final_text')
        preprocess_result = preprocess_text(text)
        preprocessed = preprocess_result['final_text']
        
        # Vectorize
        X = self.vectorizer.transform([preprocessed])
        
        # Predict
        pred_encoded = self.trainer.predict(X)[0]
        proba = self.trainer.predict_proba(X)[0]
        
        # Get label names
        label_mapping = self.trainer.get_label_mapping()
        pred_label = label_mapping[pred_encoded]
        confidence = np.max(proba)
        
        # Probability dict
        proba_dict = {label_mapping[i]: prob for i, prob in enumerate(proba)}
        
        # Sort probabilities
        sorted_proba = sorted(proba_dict.items(), key=lambda x: x[1], reverse=True)
        
        return {
            'original_text': text,
            'preprocessed_text': preprocessed,
            'prediction': pred_label,
            'prediction_encoded': pred_encoded,
            'confidence': confidence,
            'probabilities': proba_dict,
            'top_probability': confidence,
            'all_probabilities_sorted': sorted_proba
        }
    
    def predict_batch(self, preprocessed_texts, original_texts=None):
        """
        Predict sentiment for batch of preprocessed texts.
        
        Parameters:
        -----------
        preprocessed_texts : list of str
            Preprocessed texts (space-separated tokens)
        original_texts : list of str (optional)
            Original texts before preprocessing
        
        Returns:
        --------
        result : dict
            Batch prediction result with keys:
            - predictions: list of str (sentiment labels)
            - predictions_encoded: array
            - probabilities: list of dict (label -> prob for each sample)
            - confidences: list of float
            - count: int
            - original_texts: list (if provided)
        """
        # Vectorize
        X = self.vectorizer.transform(preprocessed_texts)
        
        # Predict
        pred_encoded = self.trainer.predict(X)
        proba = self.trainer.predict_proba(X)
        
        # Get label names
        label_mapping = self.trainer.get_label_mapping()
        predictions = [label_mapping[p] for p in pred_encoded]
        confidences = [np.max(p) for p in proba]
        
        # Probability dicts
        proba_list = []
        for p in proba:
            proba_dict = {label_mapping[i]: prob for i, prob in enumerate(p)}
            proba_list.append(proba_dict)
        
        result = {
            'predictions': predictions,
            'predictions_encoded': pred_encoded,
            'probabilities': proba_list,
            'confidences': confidences,
            'count': len(preprocessed_texts)
        }
        
        if original_texts is not None:
            result['original_texts'] = original_texts
        
        return result
    
    def predict_dataframe(self, df, preprocessed_text_column,
                         original_text_column=None):
        """
        Predict sentiment for all rows in DataFrame.
        
        Adds columns: sentiment_prediction, sentiment_encoded, confidence,
        and probability columns for each label in the fitted encoder order.
        
        Parameters:
        -----------
        df : DataFrame
            Input DataFrame
        preprocessed_text_column : str
            Column name with preprocessed texts
        original_text_column : str (optional)
            Column name with original texts
        
        Returns:
        --------
        result_df : DataFrame
            DataFrame with added prediction columns
        """
        result_df = df.copy()
        
        texts = df[preprocessed_text_column].fillna('').astype(str).tolist()
        X = self.vectorizer.transform(texts)
        
        # Predict
        pred_encoded = self.trainer.predict(X)
        proba = self.trainer.predict_proba(X)
        
        # Get label names
        label_mapping = self.trainer.get_label_mapping()
        predictions = [label_mapping[p] for p in pred_encoded]
        confidences = [np.max(p) for p in proba]
        
        # Add columns
        result_df['sentiment_prediction'] = predictions
        result_df['sentiment_encoded'] = pred_encoded
        result_df['confidence'] = confidences
        
        # Probability columns based on the actual LabelEncoder order
        label_order = self._get_label_order()
        for idx, label in enumerate(label_order):
            result_df[f'prob_{label}'] = proba[:, idx]

        # Backward-compatible aliases for the common sentiment labels.
        # These aliases follow the fitted encoder order instead of assumptions.
        alias_map = {
            'positif': 'prob_positif',
            'negatif': 'prob_negatif',
            'netral': 'prob_netral',
        }
        for label, column_name in alias_map.items():
            if label in label_order:
                result_df[column_name] = result_df[f'prob_{label}']

        return result_df
    
    def get_prediction_summary(self, predictions):
        """
        Get summary statistics of predictions.
        
        Parameters:
        -----------
        predictions : list of str
            Prediction results
        
        Returns:
        --------
        summary : str
            Formatted summary
        """
        counts = Counter(predictions)
        total = len(predictions)
        
        summary = "Prediction Summary:\n"
        for label in self._get_label_order():
            count = counts.get(label, 0)
            pct = count / total * 100 if total > 0 else 0
            summary += f"  {label}: {count} ({pct:.1f}%)\n"
        
        return summary
    
    def get_uncertain_predictions(self, predictions, confidence_threshold=0.6):
        """
        Find predictions with low confidence.
        
        Parameters:
        -----------
        predictions : list of dict
            Prediction results (from predict_batch)
        confidence_threshold : float
            Confidence threshold
        
        Returns:
        --------
        uncertain_indices : list
            Indices of uncertain predictions
        """
        if isinstance(predictions, dict) and 'confidences' in predictions:
            confidences = predictions['confidences']
        else:
            # Assume predictions is a list of dicts
            confidences = [p.get('confidence', 1.0) for p in predictions]
        
        return [i for i, conf in enumerate(confidences) if conf < confidence_threshold]
