"""
State manager for managing application state across pages
Handles dataset, preprocessing results, models, and classification results
"""

import threading
from typing import Any, Callable, Dict, List, Optional
import pandas as pd


class StateManager:
    """
    Centralized state management for the application.
    Stores: dataset, preprocessing results, model, classification results, metrics
    """
    
    _instance = None
    _lock = threading.Lock()
    
    def __new__(cls):
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = super().__new__(cls)
                    cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        self._initialized = True
        
        # State storage
        self._state: Dict[str, Any] = {
            'raw_dataset': None,              # Original dataset from upload
            'processed_dataset': None,        # Preprocessed dataset
            'preprocessing_stats': {},        # Statistics from preprocessing
            'model': None,                    # Trained ML model
            'trainer': None,                  # Model trainer object (for evaluation)
            'tfidf_vectorizer': None,        # TF-IDF vectorizer
            'predictions': None,              # Classification predictions
            'probabilities': None,            # Prediction probabilities
            'predictions_df': None,           # Predictions dataframe (for search)
            'metrics': {},                    # Evaluation metrics
            'confusion_matrix': None,         # Confusion matrix data
            'current_page': 'dashboard',      # Current page
            'dataset_info': {},               # Info about current dataset
        }
        
        # Callbacks for state changes
        self._listeners: Dict[str, List[Callable]] = {}
    
    def set_state(self, key: str, value: Any) -> None:
        """
        Set state value and notify listeners
        
        Args:
            key: State key to set
            value: Value to set
        """
        if key in self._state:
            self._state[key] = value
            self._notify_listeners(key)
    
    def get_state(self, key: str, default: Any = None) -> Any:
        """
        Get state value
        
        Args:
            key: State key to retrieve
            default: Default value if key not found
            
        Returns:
            State value or default
        """
        return self._state.get(key, default)
    
    def update_state(self, updates: Dict[str, Any]) -> None:
        """
        Update multiple state values at once
        
        Args:
            updates: Dictionary of key-value pairs to update
        """
        updates = self._apply_dependency_resets(updates)
        for key, value in updates.items():
            if key in self._state:
                self._state[key] = value
                self._notify_listeners(key)

    def _apply_dependency_resets(self, updates: Dict[str, Any]) -> Dict[str, Any]:
        """Cascade resets when upstream dataset/preprocessing state changes."""
        cascaded_updates = dict(updates)

        if 'raw_dataset' in updates:
            raw_dataset = updates['raw_dataset']
            cascaded_updates.update(self._preprocessing_reset_values())
            cascaded_updates.update(self._model_reset_values())
            cascaded_updates['raw_dataset'] = raw_dataset

        if 'processed_dataset' in updates and 'raw_dataset' not in updates:
            processed_dataset = updates['processed_dataset']
            cascaded_updates.update(self._model_reset_values())
            cascaded_updates['processed_dataset'] = processed_dataset
            if processed_dataset is None and 'preprocessing_stats' not in updates:
                cascaded_updates['preprocessing_stats'] = {}

        return cascaded_updates

    def _preprocessing_reset_values(self) -> Dict[str, Any]:
        """Return fresh preprocessing reset values."""
        return {
            'processed_dataset': None,
            'preprocessing_stats': {},
        }

    def _model_reset_values(self) -> Dict[str, Any]:
        """Return fresh model reset values."""
        return {
            'model': None,
            'trainer': None,
            'tfidf_vectorizer': None,
            'predictions': None,
            'probabilities': None,
            'predictions_df': None,
            'metrics': {},
            'confusion_matrix': None,
        }
    
    def subscribe(self, key: str, callback: Callable) -> None:
        """
        Subscribe to state changes for a specific key
        
        Args:
            key: State key to listen to
            callback: Function to call when state changes
        """
        if key not in self._listeners:
            self._listeners[key] = []
        self._listeners[key].append(callback)
    
    def unsubscribe(self, key: str, callback: Callable) -> None:
        """
        Unsubscribe from state changes
        
        Args:
            key: State key
            callback: Function to unsubscribe
        """
        if key in self._listeners and callback in self._listeners[key]:
            self._listeners[key].remove(callback)
    
    def _notify_listeners(self, key: str) -> None:
        """Notify all listeners of a state change"""
        if key in self._listeners:
            value = self._state[key]
            for callback in self._listeners[key]:
                try:
                    callback(value)
                except Exception as e:
                    print(f"Error notifying listener for {key}: {e}")
    
    def clear_all(self) -> None:
        """Clear all state data"""
        for key in self._state:
            self._state[key] = None
        self._state['preprocessing_stats'] = {}
        self._state['metrics'] = {}
        self._state['dataset_info'] = {}
        self._state['current_page'] = 'dashboard'
        self._listeners.clear()
    
    def reset_preprocessing(self) -> None:
        """Reset preprocessing-related state and derived model results"""
        self.update_state({
            'processed_dataset': None,
            'preprocessing_stats': {}
        })
    
    def reset_model(self) -> None:
        """Reset model-related state"""
        for key, value in self._model_reset_values().items():
            self._state[key] = value
    
    def has_dataset(self) -> bool:
        """Check if dataset is loaded"""
        return self._state['raw_dataset'] is not None
    
    def has_processed_data(self) -> bool:
        """Check if data has been preprocessed"""
        return self._state['processed_dataset'] is not None
    
    def has_model(self) -> bool:
        """Check if model is trained"""
        return self._state['model'] is not None
    
    def has_predictions(self) -> bool:
        """Check if predictions have been made"""
        return self._state['predictions'] is not None

    def get_classification_results(self) -> Optional[pd.DataFrame]:
        """Get classification results dataframe for search/visualization pages"""
        predictions_df = self._state.get('predictions_df')
        if predictions_df is None:
            return None
        return predictions_df

    def has_classification_results(self) -> bool:
        """Check if classification results are available"""
        predictions_df = self.get_classification_results()
        return predictions_df is not None and not predictions_df.empty


# Singleton instance
state_manager = StateManager()
