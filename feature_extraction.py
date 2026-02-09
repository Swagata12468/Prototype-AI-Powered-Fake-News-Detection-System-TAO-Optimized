import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from textblob import TextBlob
import textstat
import re
from collections import Counter

class FeatureExtractor:
    def __init__(self, max_features=5000):
        self.tfidf_vectorizer = TfidfVectorizer(
            max_features=max_features,
            ngram_range=(1, 2),
            stop_words='english'
        )
        self.is_fitted = False
        
    def extract_linguistic_features(self, text):
        """
        Extract linguistic and style-based features
        """
        if not text or not isinstance(text, str):
            return {
                'char_count': 0,
                'word_count': 0,
                'sentence_count': 0,
                'avg_word_length': 0,
                'avg_sentence_length': 0,
                'capital_ratio': 0,
                'exclamation_count': 0,
                'question_count': 0,
                'unique_word_ratio': 0,
                'readability_score': 0,
                'sentiment_polarity': 0,
                'sentiment_subjectivity': 0
            }
        
        # Basic text statistics
        char_count = len(text)
        words = text.split()
        word_count = len(words)
        sentences = re.split(r'[.!?]+', text)
        sentence_count = len([s for s in sentences if s.strip()])
        
        # Average calculations
        avg_word_length = np.mean([len(word) for word in words]) if word_count > 0 else 0
        avg_sentence_length = word_count / sentence_count if sentence_count > 0 else 0
        
        # Capitalization features
        capital_ratio = sum(1 for char in text if char.isupper()) / char_count if char_count > 0 else 0
        
        # Punctuation features
        exclamation_count = text.count('!')
        question_count = text.count('?')
        
        # Vocabulary richness
        unique_word_ratio = len(set(words)) / word_count if word_count > 0 else 0
        
        # Readability score
        readability_score = textstat.flesch_reading_ease(text)
        
        # Sentiment analysis
        blob = TextBlob(text)
        sentiment_polarity = blob.sentiment.polarity
        sentiment_subjectivity = blob.sentiment.subjectivity
        
        return {
            'char_count': char_count,
            'word_count': word_count,
            'sentence_count': sentence_count,
            'avg_word_length': avg_word_length,
            'avg_sentence_length': avg_sentence_length,
            'capital_ratio': capital_ratio,
            'exclamation_count': exclamation_count,
            'question_count': question_count,
            'unique_word_ratio': unique_word_ratio,
            'readability_score': readability_score,
            'sentiment_polarity': sentiment_polarity,
            'sentiment_subjectivity': sentiment_subjectivity
        }
    
    def fit_tfidf(self, texts):
        """
        Fit TF-IDF vectorizer on training texts
        """
        self.tfidf_vectorizer.fit(texts)
        self.is_fitted = True
    
    def transform_tfidf(self, texts):
        """
        Transform texts to TF-IDF features
        """
        if not self.is_fitted:
            raise ValueError("TF-IDF vectorizer must be fitted first")
        return self.tfidf_vectorizer.transform(texts)
    
    def extract_all_features(self, texts, use_tfidf=True):
        """
        Extract all features for a list of texts
        """
        linguistic_features = []
        
        for text in texts:
            ling_feats = self.extract_linguistic_features(text)
            linguistic_features.append(list(ling_feats.values()))
        
        # Convert to numpy array
        ling_array = np.array(linguistic_features)
        
        if use_tfidf and self.is_fitted:
            tfidf_features = self.transform_tfidf(texts)
            tfidf_array = tfidf_features.toarray()
            
            # Combine features
            all_features = np.hstack([ling_array, tfidf_array])
        else:
            all_features = ling_array
        
        return all_features