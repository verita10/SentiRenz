"""
TF-IDF Vectorization Engine

Wrapper around sklearn's TfidfVectorizer for consistent interface with
configuration persistence and vocabulary management.
"""

from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np


class TfidfEngine:
    """
    TF-IDF vectorizer engine for converting text tokens to numerical vectors.
    
    Parameters:
    -----------
    max_features : int (default=5000)
        Maximum number of features (vocabulary size) to keep
    ngram_range : tuple (default=(1,2))
        N-gram range for tokenization
    use_idf : bool (default=True)
        Enable IDF weighting
    min_df : int or float (default=1)
        Minimum document frequency
    max_df : float (default=1.0)
        Maximum document frequency
    """
    
    def __init__(self, max_features=5000, ngram_range=(1, 2), use_idf=True,
                 min_df=1, max_df=1.0):
        self.max_features = max_features
        self.ngram_range = ngram_range
        self.use_idf = use_idf
        self.min_df = min_df
        self.max_df = max_df
        
        # Initialize sklearn vectorizer
        self.vectorizer = TfidfVectorizer(
            max_features=max_features,
            ngram_range=ngram_range,
            use_idf=use_idf,
            min_df=min_df,
            max_df=max_df,
            token_pattern=r'\S+',  # Treat preprocessed tokens as units
            strip_accents=None,
            lowercase=False  # Already lowercase from preprocessing
        )
        
        self.is_fitted = False
    
    def fit(self, texts):
        """
        Fit vectorizer on training texts.
        
        Parameters:
        -----------
        texts : list of str
            Training texts (space-separated tokens)
        
        Returns:
        --------
        self : TfidfEngine
        """
        self.vectorizer.fit(texts)
        self.is_fitted = True
        return self
    
    def transform(self, texts):
        """
        Transform texts to TF-IDF vectors.
        
        Parameters:
        -----------
        texts : list of str
            Texts to transform (space-separated tokens)
        
        Returns:
        --------
        X : sparse matrix (CSR format)
            TF-IDF vector matrix of shape (n_samples, n_features)
        """
        if not self.is_fitted:
            raise ValueError("Vectorizer not fitted. Call fit() first.")
        return self.vectorizer.transform(texts)
    
    def fit_transform(self, texts):
        """
        Fit vectorizer and transform texts in one step.
        
        Parameters:
        -----------
        texts : list of str
            Training texts (space-separated tokens)
        
        Returns:
        --------
        X : sparse matrix (CSR format)
            TF-IDF vector matrix of shape (n_samples, n_features)
        """
        X = self.vectorizer.fit_transform(texts)
        self.is_fitted = True
        return X
    
    def get_feature_names(self):
        """
        Get feature names (vocabulary terms).
        
        Returns:
        --------
        features : array of str
            Feature/vocabulary terms
        """
        if not self.is_fitted:
            raise ValueError("Vectorizer not fitted. Call fit() first.")
        return self.vectorizer.get_feature_names_out()
    
    def get_vocabulary_size(self):
        """
        Get number of features in vocabulary.
        
        Returns:
        --------
        size : int
            Number of features
        """
        if not self.is_fitted:
            raise ValueError("Vectorizer not fitted. Call fit() first.")
        return len(self.vectorizer.get_feature_names_out())
    
    def get_vectorizer_info(self):
        """
        Get vectorizer configuration and statistics.
        
        Returns:
        --------
        info : dict
            Configuration and statistics
        """
        return {
            'max_features': self.max_features,
            'ngram_range': self.ngram_range,
            'use_idf': self.use_idf,
            'min_df': self.min_df,
            'max_df': self.max_df,
            'is_fitted': self.is_fitted,
            'vocabulary_size': self.get_vocabulary_size() if self.is_fitted else None
        }
    
    def transform_from_tokens(self, token_lists):
        """
        Transform list of token lists to TF-IDF vectors.
        
        Parameters:
        -----------
        token_lists : list of list of str
            List of token lists
        
        Returns:
        --------
        X : sparse matrix
            TF-IDF vectors
        """
        texts = [' '.join(tokens) for tokens in token_lists]
        return self.transform(texts)
    
    def get_top_features(self, n=20):
        """
        Get top N features by IDF weight.
        
        Parameters:
        -----------
        n : int (default=20)
            Number of top features
        
        Returns:
        --------
        features : list of tuple (feature_name, idf_weight)
            Top N features sorted by IDF weight
        """
        if not self.is_fitted:
            raise ValueError("Vectorizer not fitted. Call fit() first.")
        
        feature_names = self.get_feature_names()
        idf_weights = self.vectorizer.idf_
        
        # Sort by IDF weight
        sorted_indices = np.argsort(idf_weights)[::-1][:n]
        
        return [(feature_names[i], idf_weights[i]) for i in sorted_indices]
