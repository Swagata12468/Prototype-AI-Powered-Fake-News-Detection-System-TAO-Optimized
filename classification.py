import numpy as np
import joblib
import os

from data_preprocessing import TextPreprocessor
from feature_extraction import FeatureExtractor
from tao_optimization import TAOOptimizer

class FakeNewsClassifier:
    """
    Main classifier for fake news detection
    """
    def __init__(self, api_key):
        self.api_key = api_key
        self.preprocessor = TextPreprocessor()
        self.feature_extractor = FeatureExtractor()
        self.tao_model = TAOOptimizer()
        self.is_trained = False
        
    def prepare_training_data(self):
        """
        Prepare or load training data
        Note: In production, you would use a real dataset
        For demo purposes, we'll create synthetic data
        """
        # This is a simplified version - in reality, you'd load from CSV/database
        real_news_examples = [
            "Scientists discover new renewable energy source that could power cities",
            "International space station completes successful mission",
            "New healthcare initiative improves patient outcomes significantly",
            "Global economic forum addresses climate change challenges",
            "Breakthrough in quantum computing announced by research team"
        ]
        
        fake_news_examples = [
            "Government secretly adding microchips to vaccines to track population",
            "Aliens contacted world leaders but information is being suppressed",
            "New miracle cure can solve all health problems instantly",
            "Secret society controls world events from behind the scenes",
            "Fake moon landing evidence finally revealed after decades"
        ]
        
        # Create balanced dataset
        texts = real_news_examples + fake_news_examples
        labels = [0] * len(real_news_examples) + [1] * len(fake_news_examples)  # 0=real, 1=fake
        
        return texts, labels
    
    def train_model(self):
        """
        Train the fake news detection model
        """
        print("Preparing training data...")
        texts, labels = self.prepare_training_data()
        
        print("Preprocessing texts...")
        processed_texts = [self.preprocessor.preprocess_article(text) for text in texts]
        
        print("Extracting features...")
        self.feature_extractor.fit_tfidf(processed_texts)
        features = self.feature_extractor.extract_all_features(processed_texts)
        
        print("Training TAO model...")
        self.tao_model.fit(features, labels)
        
        self.is_trained = True
        print("Model training completed!")
        
        # Save model
        self.save_model('fake_news_model.pkl')
        
        return self
    
    def predict_article(self, title, content):
        """
        Predict if a single article is fake news
        """
        if not self.is_trained:
            self.load_model('fake_news_model.pkl')
        
        # Combine title and content
        full_text = f"{title} {content}"
        
        # Preprocess
        processed_text = self.preprocessor.preprocess_article(full_text)
        
        # Extract features
        features = self.feature_extractor.extract_all_features([processed_text])
        
        # Predict
        prediction = self.tao_model.predict(features)[0]
        probability = self.tao_model.predict_proba(features)[0]
        confidence = self.tao_model.get_confidence(features)[0]
        
        result = {
            'prediction': 'FAKE' if prediction == 1 else 'REAL',
            'confidence': confidence,
            'fake_probability': probability[1],
            'real_probability': probability[0]
        }
        
        return result
    
    def analyze_multiple_articles(self, articles):
        """
        Analyze multiple articles at once
        """
        results = []
        
        for article in articles:
            result = self.predict_article(article['title'], article['content'])
            result.update({
                'title': article['title'],
                'source': article.get('source', ''),
                'url': article.get('url', '')
            })
            results.append(result)
        
        return results
    
    def save_model(self, filepath):
        """
        Save the complete model pipeline
        """
        model_data = {
            'feature_extractor': self.feature_extractor,
            'tao_model': self.tao_model,
            'is_trained': self.is_trained
        }
        joblib.dump(model_data, filepath)
    
    def load_model(self, filepath):
        """
        Load the complete model pipeline
        """
        if os.path.exists(filepath):
            model_data = joblib.load(filepath)
            self.feature_extractor = model_data['feature_extractor']
            self.tao_model = model_data['tao_model']
            self.is_trained = model_data['is_trained']
        else:
            print("No saved model found. Training new model...")
            self.train_model()