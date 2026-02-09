from classification import FakeNewsClassifier

print("Creating sample fake news detection model...")

# Create sample data for initial model
sample_texts = [
    'This is a reliable news article with factual information and verified sources.',
    'Breaking news that is completely fake and made up for malicious purposes.',
    'Official statement from government authorities about current events.',
    'Fabricated story designed to mislead readers and spread misinformation.',
    'Scientific research findings published in peer-reviewed journal.',
    'Conspiracy theory with no evidence and false claims about reality.',
    'Real news report with accurate information and credible sources.',
    'Fake news story spreading false information about important topics.',
    'Government announcement with official data and statistics.',
    'Hoax story created to deceive the public and cause panic.',
    'Journalistic investigation with multiple verified sources.',
    'Misinformation campaign targeting specific groups or individuals.',
    'Educational content based on scientific evidence and research.',
    'Propaganda material designed to manipulate public opinion.',
    'Factual reporting with transparent methodology and sources.',
    'Clickbait headline with exaggerated or false claims.'
]
sample_labels = [0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1, 0, 1]  # 0 = real, 1 = fake

print(f"Training with {len(sample_texts)} sample articles...")

# Train and save model
classifier = FakeNewsClassifier()
accuracy = classifier.train(sample_texts, sample_labels)
classifier.save_model('fake_news_model.pkl')

print(f"Model created with accuracy: {accuracy:.4f}")
print("Sample model created successfully!")