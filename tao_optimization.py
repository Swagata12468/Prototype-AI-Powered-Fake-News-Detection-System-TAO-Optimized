import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import joblib

class TAOOptimizer:
    """
    Threshold Adaptive Optimization for Fake News Detection
    """
    def __init__(self, base_model=None, initial_threshold=0.5):
        self.base_model = base_model or RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            min_samples_split=5,
            random_state=42
        )
        self.threshold = initial_threshold
        self.threshold_history = []
        self.performance_history = []
        
    def fit(self, X, y, validation_size=0.2):
        """
        Fit model with adaptive threshold optimization
        """
        # Split data
        X_train, X_val, y_train, y_val = train_test_split(
            X, y, test_size=validation_size, random_state=42, stratify=y
        )
        
        # Train base model
        self.base_model.fit(X_train, y_train)
        
        # Optimize threshold on validation set
        self.optimize_threshold(X_val, y_val)
        
        return self
    
    def optimize_threshold(self, X_val, y_val):
        """
        Find optimal classification threshold
        """
        # Get prediction probabilities
        y_proba = self.base_model.predict_proba(X_val)[:, 1]
        
        # Try different thresholds and find the one with best F1 score
        best_threshold = 0.5
        best_f1 = 0
        
        for threshold in np.arange(0.3, 0.7, 0.01):
            y_pred = (y_proba >= threshold).astype(int)
            f1 = f1_score(y_val, y_pred)
            
            if f1 > best_f1:
                best_f1 = f1
                best_threshold = threshold
        
        self.threshold = best_threshold
        self.threshold_history.append(best_threshold)
        
        print(f"Optimized threshold: {best_threshold:.3f}, F1-score: {best_f1:.3f}")
    
    def predict(self, X):
        """
        Predict using optimized threshold
        """
        y_proba = self.base_model.predict_proba(X)[:, 1]
        return (y_proba >= self.threshold).astype(int)
    
    def predict_proba(self, X):
        """
        Get prediction probabilities
        """
        return self.base_model.predict_proba(X)
    
    def get_confidence(self, X):
        """
        Get confidence scores
        """
        proba = self.predict_proba(X)
        return np.max(proba, axis=1)
    
    def evaluate(self, X, y):
        """
        Comprehensive model evaluation
        """
        y_pred = self.predict(X)
        
        accuracy = accuracy_score(y, y_pred)
        precision = precision_score(y, y_pred)
        recall = recall_score(y, y_pred)
        f1 = f1_score(y, y_pred)
        
        metrics = {
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1_score': f1,
            'threshold': self.threshold
        }
        
        self.performance_history.append(metrics)
        return metrics
    
    def save_model(self, filepath):
        """
        Save trained model
        """
        joblib.dump({
            'model': self.base_model,
            'threshold': self.threshold,
            'threshold_history': self.threshold_history,
            'performance_history': self.performance_history
        }, filepath)
    
    def load_model(self, filepath):
        """
        Load trained model
        """
        loaded = joblib.load(filepath)
        self.base_model = loaded['model']
        self.threshold = loaded['threshold']
        self.threshold_history = loaded['threshold_history']
        self.performance_history = loaded['performance_history']
        return self