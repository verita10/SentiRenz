#!/usr/bin/env python
"""Quick script to check label and prediction distribution"""

import pandas as pd
import numpy as np
from sklearn.metrics import classification_report
from preprocessing.preprocessing_pipeline import preprocess_pipeline
from ml.trainer import ModelTrainer
from ml.tfidf_engine import TfidfEngine
from data.demo_data import get_demo_dataset

# Load dataset
print("=" * 80)
print("CHECKING LABEL AND PREDICTION DISTRIBUTION")
print("=" * 80)

df = get_demo_dataset()

# Preprocess
print("\n[1] Loading demo dataset...")
print(f"Dataset: {len(df)} rows")

result = preprocess_pipeline(df, 'teks_ulasan')
processed_df = result['processed_dataframe']
stats = result['statistics']
print(f"After preprocessing: {len(processed_df)} rows")

# Vectorize
print("\n[2] Vectorizing with TF-IDF...")
vectorizer = TfidfEngine()
X = vectorizer.fit_transform(processed_df['teks_ulasan'])
y_str = processed_df['label'].values

# Train model
print("[3] Training model...")
trainer = ModelTrainer()
y_encoded = trainer.encode_labels(y_str)
X_train, X_test, y_train, y_test = trainer.split_data(X, y_encoded)
trainer.train(X_train, y_train)

# Make predictions
print("[4] Making predictions...")
y_pred = trainer.predict(X_test)
y_pred_decoded = trainer.decode_labels(y_pred)
y_test_decoded = trainer.decode_labels(y_test)

print("\n" + "=" * 80)
print("HASIL ANALISIS")
print("=" * 80)

print("\nDistribusi Label Asli (Original Labels)")
print(pd.Series(y_test_decoded).value_counts())

print("\nDistribusi Prediksi (Predictions)")
print(pd.Series(y_pred_decoded).value_counts())

print("\nClassification Report")
print(classification_report(y_test_decoded, y_pred_decoded))

# Additional analysis
print("\n" + "=" * 80)
print("ANALISIS MENDALAM (DETAILED ANALYSIS)")
print("=" * 80)

cm = pd.crosstab(pd.Series(y_test_decoded, name='Actual'), 
                  pd.Series(y_pred_decoded, name='Predicted'))
print("\nConfusion Matrix:")
print(cm)

# Per-class accuracy
print("\nPer-Class Accuracy:")
for label in cm.index:
    if label in cm.columns:
        correct = cm.loc[label, label]
        total = cm.loc[label].sum()
        acc = correct / total if total > 0 else 0
        print(f"  {label}: {acc*100:.1f}% ({int(correct)}/{int(total)})")
    else:
        print(f"  {label}: 0.0% (0 correctly predicted)")
