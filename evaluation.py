import data_collection
import data_preprocessing
import feature_extraction
import classification
import joblib

def evaluate_system(model_path="fake_news_model.pkl"):
    """Evaluates the system using a dummy dataset."""

    # Load the model
    model = joblib.load(model_path)

    # Dummy dataset
    texts = [
        "This is a positive news article.",
        "This is a negative and fake news article.",
        "This is a neutral news article.",
        "This is a real news article about the economy.",
        "Breaking: Scientists discover new planet.",
        "Conspiracy theory: Government is hiding aliens."
    ]
    labels = [1, 0, 1, 1, 1, 0]  # 0: fake, 1: real

    # Preprocess the texts
    preprocessed_texts = [data_preprocessing.preprocess_text(text) for text in texts]

    # Extract features
    feature_matrix, _ = feature_extraction.extract_features(preprocessed_texts)

    # Predict the labels
    predictions = classification.predict(model, feature_matrix)

    # Evaluate the model
    accuracy = classification.accuracy_score(labels, predictions)
    report = classification.classification_report(labels, predictions)

    print(f"Accuracy: {accuracy}")
    print(f"Classification Report:\n{report}")

if __name__ == '__main__':
    # Example usage
    evaluate_system()