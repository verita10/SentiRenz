"""
Model Trainer

Handles Multinomial Naive Bayes training pipeline including:
- Label encoding/decoding
- Stratified train-test split
- Model training
- Evaluation
"""

from sklearn.naive_bayes import MultinomialNB
from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score, f1_score,
    confusion_matrix, classification_report
)
import numpy as np
import pandas as pd


def _normalize_label(label):
    """Normalize sentiment labels before LabelEncoder sees them."""
    return str(label).strip().lower()


class ModelTrainer:
    """
    Multinomial Naive Bayes model trainer with label encoding and evaluation.
    
    Parameters:
    -----------
    alpha : float (default=1.0)
        Laplace/Lidstone smoothing parameter
    fit_prior : bool (default=False)
        Whether to learn class prior probabilities
    test_size : float (default=0.2)
        Test set size (0.0-1.0)
    random_state : int (default=42)
        Random seed for reproducibility
    stratify : bool (default=True)
        Whether to use stratified split
    """
    
    def __init__(self, alpha=1.0, fit_prior=False, test_size=0.2,
                 random_state=42, stratify=True, class_weight='balanced'):
        self.alpha = alpha
        self.fit_prior = fit_prior
        self.test_size = test_size
        self.random_state = random_state
        self.stratify = stratify
        self.class_weight = class_weight  # ISSUE-1 FIX: class weight untuk imbalanced data

        self.model = None
        self.label_encoder = LabelEncoder()
        self.is_trained = False

        # Training data
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None

        # Metrics
        self.metrics = {}
    
    def encode_labels(self, labels):
        """
        Encode string labels to integers without refitting an existing encoder.
        
        Parameters:
        -----------
        labels : list of str
            Labels to encode
        
        Returns:
        --------
        encoded : array
            Encoded labels (0, 1, 2)
        """
        if self._is_label_encoder_fitted():
            return self.transform_labels(labels)

        return self.fit_labels(labels)

    def fit_labels(self, labels):
        """
        Fit label encoder and encode labels.

        Parameters:
        -----------
        labels : list of str
            Labels to fit and encode

        Returns:
        --------
        encoded : array
            Encoded labels
        """
        normalized_labels = [_normalize_label(label) for label in labels]
        return self.label_encoder.fit_transform(normalized_labels)

    def transform_labels(self, labels):
        """
        Encode labels using the existing label mapping.

        Parameters:
        -----------
        labels : list of str
            Labels to encode

        Returns:
        --------
        encoded : array
            Encoded labels
        """
        if not self._is_label_encoder_fitted():
            raise ValueError("Label encoder not fitted. Call fit_labels() first.")

        normalized_labels = [_normalize_label(label) for label in labels]
        return self.label_encoder.transform(normalized_labels)

    def _is_label_encoder_fitted(self):
        """Check whether LabelEncoder already has a stable mapping."""
        return hasattr(self.label_encoder, 'classes_')
    
    def decode_labels(self, encoded_labels):
        """
        Decode integer labels back to strings.
        
        Parameters:
        -----------
        encoded_labels : array
            Encoded labels (0, 1, 2)
        
        Returns:
        --------
        labels : array
            Decoded string labels
        """
        return self.label_encoder.inverse_transform(encoded_labels)
    
    def get_label_mapping(self):
        """
        Get mapping from encoded to string labels.
        
        Returns:
        --------
        mapping : dict
            {encoded_int: label_str}
        """
        return {i: label for i, label in enumerate(self.label_encoder.classes_)}
    
    def _format_label_for_error(self, label):
        """Format encoded labels as readable class names for validation errors."""
        if hasattr(self.label_encoder, 'classes_'):
            try:
                return str(self.label_encoder.inverse_transform([int(label)])[0])
            except (ValueError, TypeError):
                return str(label)
        return str(label)
    
    def _get_split_sizes(self, n_samples):
        """Calculate train/test row counts using the configured test_size."""
        if isinstance(self.test_size, float):
            n_test = int(np.ceil(n_samples * self.test_size))
        else:
            n_test = int(self.test_size)
        return n_samples - n_test, n_test
    
    def validate_stratified_split(self, y_labels):
        """Validate labels before stratified train/test split."""
        if not self.stratify:
            return
        
        y_array = np.asarray(y_labels)
        unique_labels, counts = np.unique(y_array, return_counts=True)
        underfilled_classes = [
            (label, count)
            for label, count in zip(unique_labels, counts)
            if count < 2
        ]
        
        if underfilled_classes:
            class_details = ", ".join(
                f"{self._format_label_for_error(label)} ({count} data)"
                for label, count in underfilled_classes
            )
            raise ValueError(
                "Stratified train/test split membutuhkan minimal 2 data "
                "pada setiap kelas. "
                f"Kelas dengan data kurang: {class_details}."
            )
        
        n_classes = len(unique_labels)
        n_train, n_test = self._get_split_sizes(len(y_array))
        
        if n_test < n_classes:
            raise ValueError(
                "Stratified train/test split membutuhkan jumlah data test "
                "minimal sama dengan jumlah kelas. "
                f"Dengan test_size={self.test_size}, data test hanya {n_test} "
                f"untuk {n_classes} kelas."
            )
        
        if n_train < n_classes:
            raise ValueError(
                "Stratified train/test split membutuhkan jumlah data train "
                "minimal sama dengan jumlah kelas. "
                f"Dengan test_size={self.test_size}, data train hanya {n_train} "
                f"untuk {n_classes} kelas."
            )
    
    def split_data(self, X_vectors, y_labels):
        """
        Split data into train and test sets.
        
        Parameters:
        -----------
        X_vectors : sparse matrix
            Feature vectors (TF-IDF)
        y_labels : array
            Encoded labels
        
        Returns:
        --------
        X_train, X_test, y_train, y_test : tuple
            Split datasets
        """
        encoded_labels = y_labels
        self.validate_stratified_split(encoded_labels)
        stratify_arg = encoded_labels if self.stratify else None
        
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            X_vectors,
            encoded_labels,
            test_size=self.test_size,
            random_state=self.random_state,
            stratify=stratify_arg
        )
        
        return self.X_train, self.X_test, self.y_train, self.y_test

    def oversample_training_texts(self, train_texts, train_labels):
        """
        Balance train texts/labels before TF-IDF fitting.

        Only the training split should be passed here. Test data must remain
        untouched so evaluation still reflects held-out data.

        Parameters:
        -----------
        train_texts : list of str
            Training texts before vectorization
        train_labels : array-like
            Encoded training labels

        Returns:
        --------
        balanced_texts, balanced_labels : tuple
            Oversampled training texts and labels with balanced class counts
        """
        if train_texts is None or train_labels is None:
            raise ValueError("Training texts and labels are required for oversampling.")

        train_df = pd.DataFrame({
            'text': list(train_texts),
            'label': np.asarray(train_labels),
        })

        if train_df.empty:
            return [], np.asarray([], dtype=np.asarray(train_labels).dtype)

        class_counts = train_df['label'].value_counts()
        max_count = int(class_counts.max())
        balanced_parts = []

        for label_value, group_df in train_df.groupby('label', sort=False):
            balanced_parts.append(group_df)
            sample_count = max_count - len(group_df)

            if sample_count > 0:
                balanced_parts.append(
                    group_df.sample(
                        n=sample_count,
                        replace=True,
                        random_state=self.random_state
                    )
                )

        balanced_df = (
            pd.concat(balanced_parts, ignore_index=True)
            .sample(frac=1, random_state=self.random_state)
            .reset_index(drop=True)
        )

        return (
            balanced_df['text'].tolist(),
            balanced_df['label'].to_numpy(dtype=np.asarray(train_labels).dtype)
        )
    
    def train(self, X_train, y_train):
        """
        Train Multinomial Naive Bayes model with optional class balancing.

        ISSUE-1 FIX: Implementasi class_weight='balanced' dengan oversampling

        Parameters:
        -----------
        X_train : sparse matrix
            Training feature vectors
        y_train : array
            Training labels (encoded)

        Returns:
        --------
        self : ModelTrainer
        """
        self.fit_prior = False

        # ISSUE-1 FIX: Apply class balancing if enabled
        if self.class_weight == 'balanced':
            X_train_balanced, y_train_balanced = self._balance_classes(X_train, y_train)
        else:
            X_train_balanced, y_train_balanced = X_train, y_train

        self.model = MultinomialNB(alpha=self.alpha, fit_prior=False)
        self.model.fit(X_train_balanced, y_train_balanced)
        self.is_trained = True
        return self

    def _balance_classes(self, X, y):
        """
        ISSUE-1 FIX: Balance classes using oversampling (bootstrap).

        Oversample kelas minoritas untuk match dengan kelas mayoritas.
        """
        rng = np.random.default_rng(self.random_state)
        unique_classes, counts = np.unique(y, return_counts=True)
        max_count = counts.max()

        balanced_indices = []
        for cls, count in zip(unique_classes, counts):
            cls_indices = np.where(y == cls)[0]
            balanced_indices.extend(cls_indices)

            if count < max_count:
                oversample_indices = rng.choice(
                    cls_indices,
                    size=max_count - count,
                    replace=True
                )
                balanced_indices.extend(oversample_indices)

        balanced_indices = np.array(balanced_indices)
        rng.shuffle(balanced_indices)

        return X[balanced_indices], y[balanced_indices]
    
    def predict(self, X):
        """
        Predict class labels.
        
        Parameters:
        -----------
        X : sparse matrix
            Feature vectors
        
        Returns:
        --------
        predictions : array
            Predicted class labels (encoded integers)
        """
        if not self.is_trained:
            raise ValueError("Model not trained. Call train() first.")
        return self.model.predict(X)
    
    def predict_proba(self, X):
        """
        Predict class probabilities.
        
        Parameters:
        -----------
        X : sparse matrix
            Feature vectors
        
        Returns:
        --------
        probabilities : array
            Probability matrix of shape (n_samples, n_classes)
        """
        if not self.is_trained:
            raise ValueError("Model not trained. Call train() first.")
        return self.model.predict_proba(X)
    
    def evaluate(self):
        """
        Evaluate model on test set.
        
        Returns:
        --------
        metrics : dict
            Evaluation metrics including accuracy, precision, recall, f1,
            confusion_matrix, classification_report, and predictions
        """
        if not self.is_trained:
            raise ValueError("Model not trained. Call train() first.")
        
        if self.X_test is None or self.y_test is None:
            raise ValueError("Test data not available. Call split_data() first.")
        
        # Predictions
        y_pred = self.predict(self.X_test)
        y_proba = self.predict_proba(self.X_test)
        
        # Overall accuracy
        accuracy = accuracy_score(self.y_test, y_pred)
        
        # Per-class metrics
        label_names = self.get_label_mapping()
        precision_dict = {}
        recall_dict = {}
        f1_dict = {}
        
        for label_code, label_name in label_names.items():
            y_true_binary = (self.y_test == label_code).astype(int)
            y_pred_binary = (y_pred == label_code).astype(int)
            
            precision_dict[label_name] = precision_score(
                y_true_binary, y_pred_binary, zero_division=0
            )
            recall_dict[label_name] = recall_score(
                y_true_binary, y_pred_binary, zero_division=0
            )
            f1_dict[label_name] = f1_score(
                y_true_binary, y_pred_binary, zero_division=0
            )
        
        # Macro averages
        precision_macro = np.mean(list(precision_dict.values()))
        recall_macro = np.mean(list(recall_dict.values()))
        f1_macro = np.mean(list(f1_dict.values()))
        
        # Confusion matrix. Explicit labels keep rows/columns aligned with
        # LabelEncoder classes even when one class has zero predictions.
        label_codes = list(label_names.keys())
        cm = confusion_matrix(self.y_test, y_pred, labels=label_codes)
        
        # Classification report
        class_report = classification_report(
            self.y_test, y_pred,
            labels=label_codes,
            target_names=list(label_names.values()),
            zero_division=0
        )
        
        self.metrics = {
            'accuracy': accuracy,
            'precision': precision_dict,
            'recall': recall_dict,
            'f1': f1_dict,
            'precision_macro': precision_macro,
            'recall_macro': recall_macro,
            'f1_macro': f1_macro,
            'confusion_matrix': cm.tolist(),
            'classification_report': class_report,
            'y_pred': y_pred,
            'y_proba': y_proba,
            'y_test': self.y_test
        }
        
        return self.metrics
    
    def get_metrics_summary(self):
        """
        Get formatted string summary of metrics.
        
        Returns:
        --------
        summary : str
            Formatted metrics summary
        """
        if not self.metrics:
            raise ValueError("No metrics available. Call evaluate() first.")
        
        summary = f"Accuracy: {self.metrics['accuracy']:.4f}\n"
        summary += f"Precision (macro): {self.metrics['precision_macro']:.4f}\n"
        summary += f"Recall (macro): {self.metrics['recall_macro']:.4f}\n"
        summary += f"F1 (macro): {self.metrics['f1_macro']:.4f}\n\n"
        summary += self.metrics['classification_report']
        
        return summary
    
    def get_training_info(self):
        """
        Get training configuration and data info.
        
        Returns:
        --------
        info : dict
            Training information
        """
        return {
            'alpha': self.alpha,
            'fit_prior': self.fit_prior,
            'test_size': self.test_size,
            'random_state': self.random_state,
            'stratify': self.stratify,
            'train_samples': self.X_train.shape[0] if self.X_train is not None else None,
            'test_samples': self.X_test.shape[0] if self.X_test is not None else None,
            'feature_count': self.X_train.shape[1] if self.X_train is not None else None,
            'is_trained': self.is_trained
        }
