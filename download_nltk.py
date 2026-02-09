import nltk
import ssl

try:
    _create_unverified_https_context = ssl._create_unverified_context
except AttributeError:
    pass
else:
    ssl._create_default_https_context = _create_unverified_https_context

# Download all required NLTK data
resources = [
    'punkt',
    'punkt_tab',
    'stopwords', 
    'wordnet',
    'averaged_perceptron_tagger',
    'vader_lexicon'
]

for resource in resources:
    try:
        print(f"Downloading {resource}...")
        nltk.download(resource, quiet=True)
        print(f"✓ {resource} downloaded successfully")
    except Exception as e:
        print(f"✗ Failed to download {resource}: {e}")

print("NLTK setup completed!")