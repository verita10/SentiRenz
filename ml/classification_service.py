"""
Classification workflow service for TF-IDF + Multinomial Naive Bayes.
"""

from dataclasses import dataclass

import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split

from ml.tfidf_engine import TfidfEngine
from ml.trainer import ModelTrainer


@dataclass
class ClassificationResult:
    """Container for classification workflow outputs."""

    trainer: ModelTrainer
    tfidf_engine: TfidfEngine
    metrics: dict
    predictions: list
    probabilities: np.ndarray
    predictions_df: pd.DataFrame
    max_confidence: np.ndarray


def run_classification_workflow(
    processed_df: pd.DataFrame,
    dataset_info: dict,
    alpha: float = 1.0,
    test_size: float = 0.2,
    max_features: int = 5000,
) -> ClassificationResult:
    """
    Run the active SentiRenz classification workflow.

    TF-IDF is fit on train texts only, test texts are transformed with the
    fitted vectorizer, and metrics come from the held-out test set.
    """
    if processed_df is None or dataset_info is None:
        raise ValueError("Dataset or dataset info not found")

    if not isinstance(dataset_info, dict):
        raise ValueError(f"Invalid dataset_info type: {type(dataset_info)}, expected dict")

    text_col = dataset_info.get('text_column')
    label_col = dataset_info.get('label_column')

    if text_col is None or label_col is None:
        raise ValueError("text_column or label_column not found in dataset_info")

    feature_col = 'preprocessed_text'
    if feature_col not in processed_df.columns:
        raise ValueError(
            "Preprocessed text column not found. "
            "Run preprocessing before classification."
        )

    text_series = processed_df[feature_col].fillna('').astype(str).str.strip()
    if not text_series.str.len().gt(0).any():
        raise ValueError(
            "All preprocessed text is empty. "
            "Review preprocessing output before classification."
        )
    texts = text_series.tolist()

    trainer = ModelTrainer(alpha=alpha, test_size=test_size)
    y_encoded = trainer.encode_labels(processed_df[label_col].tolist())
    trainer.validate_stratified_split(y_encoded)

    stratify_arg = y_encoded if trainer.stratify else None

    # ML-001 FIX: Split indices untuk tracking test set rows dengan benar
    indices = np.arange(len(texts))
    train_idx, test_idx, y_train, y_test = train_test_split(
        indices,
        y_encoded,
        test_size=trainer.test_size,
        random_state=trainer.random_state,
        stratify=stratify_arg,
    )
    train_texts = [texts[i] for i in train_idx]
    test_texts = [texts[i] for i in test_idx]
    balanced_train_texts, balanced_y_train = trainer.oversample_training_texts(
        train_texts,
        y_train,
    )

    tfidf_engine = TfidfEngine(max_features=max_features)
    trainer.X_train = tfidf_engine.fit_transform(balanced_train_texts)
    trainer.X_test = tfidf_engine.transform(test_texts)
    trainer.y_train = balanced_y_train
    trainer.y_test = y_test

    trainer.train(trainer.X_train, trainer.y_train)
    metrics = trainer.evaluate()

    # Metrics are calculated from the held-out test set above. Full-dataset
    # predictions are only for UI display, search, dashboard, wordcloud, and
    # export, so they must not replace evaluation metrics.
    X_vectors = tfidf_engine.transform(texts)
    y_pred = trainer.predict(X_vectors)
    probabilities = trainer.predict_proba(X_vectors)
    predictions = trainer.decode_labels(y_pred).tolist()
    max_confidence = np.max(probabilities, axis=1)

    predictions_df = _create_predictions_dataframe(
        processed_df,
        text_col,
        feature_col,
        label_col,
        predictions,
        probabilities,
        max_confidence,
        trainer,
    )

    return ClassificationResult(
        trainer=trainer,
        tfidf_engine=tfidf_engine,
        metrics=metrics,
        predictions=predictions,
        probabilities=probabilities,
        predictions_df=predictions_df,
        max_confidence=max_confidence,
    )


def _create_predictions_dataframe(
    processed_df: pd.DataFrame,
    text_col: str,
    feature_col: str,
    label_col: str,
    predictions: list,
    probabilities: np.ndarray,
    max_confidence: np.ndarray,
    trainer: ModelTrainer,
) -> pd.DataFrame:
    """Create predictions DataFrame with per-class probability columns."""
    predictions_df = pd.DataFrame({
        'text': processed_df[text_col].tolist(),
        'preprocessed_text': processed_df[feature_col].tolist(),
        'actual_label': processed_df[label_col].tolist(),
        'prediction': predictions,
        'confidence': max_confidence,
    })

    label_mapping = trainer.get_label_mapping()
    for idx, encoded_label in enumerate(trainer.model.classes_):
        label = label_mapping[int(encoded_label)]
        # ML-004 FIX: Gunakan idx untuk indexing probabilities yang benar
        predictions_df[f'prob_{label}'] = probabilities[:, idx]

    return predictions_df
