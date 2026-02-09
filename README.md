# 🔍 Fake News Detector with TAO Optimization

A sophisticated **real-time fake news detection system** powered by **TAO (Teaching-Adaptive Optimization)** algorithm for analyzing social media content and news articles.

[![Python Version](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![Status](https://img.shields.io/badge/status-active-success.svg)]()

---

## 📋 Table of Contents

- [Overview](#overview)
- [Features](#features)
- [System Architecture](#system-architecture)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Technical Details](#technical-details)
- [API Reference](#api-reference)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

---

## 🎯 Overview

This project implements an advanced fake news detection system designed for real-time social media monitoring. It combines natural language processing, machine learning, and the innovative TAO optimization algorithm to accurately identify misleading or false information.

### Why This Matters

In today's digital age, misinformation spreads rapidly across social media platforms. This tool helps:
- 📰 **News Organizations** - Verify stories before publication
- 🏢 **Businesses** - Monitor brand mentions and identify false claims
- 🎓 **Researchers** - Study misinformation patterns
- 👥 **Individuals** - Verify news authenticity

---

## ✨ Features

### Core Capabilities

- **🔴 Real-Time Analysis** - Fetch and analyze live news from News API
- **🧠 TAO Optimization** - Advanced machine learning algorithm for high accuracy
- **📊 Multi-Feature Analysis** - Combines linguistic, semantic, and stylistic features
- **🎯 Confidence Scoring** - Provides probability scores for predictions
- **📈 Batch Processing** - Analyze multiple articles simultaneously
- **💾 Model Persistence** - Save and load trained models
- **🔄 Continuous Learning** - Retrain models with new data

### Analysis Features

1. **Linguistic Features**
   - Character, word, and sentence count
   - Average word/sentence length
   - Capitalization ratio
   - Punctuation patterns
   - Vocabulary richness

2. **Semantic Features**
   - TF-IDF vectorization
   - N-gram analysis (unigrams and bigrams)
   - Sentiment analysis
   - Readability scores

3. **Style-Based Features**
   - Exclamation and question mark frequency
   - Unique word ratio
   - Subjectivity measures

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                     User Interface (CLI)                     │
│                        (main.py)                            │
└────────────────────────┬────────────────────────────────────┘
                         │
        ┌────────────────┼────────────────┐
        │                │                │
┌───────▼────────┐ ┌────▼──────┐ ┌──────▼────────┐
│ Data Collection│ │  Training  │ │  Prediction   │
│ (News API)     │ │   Module   │ │    Module     │
└───────┬────────┘ └────┬──────┘ └──────┬────────┘
        │               │                │
        └───────────────┼────────────────┘
                        │
        ┌───────────────┴───────────────┐
        │                               │
┌───────▼──────────┐        ┌──────────▼──────────┐
│ Text Preprocessing│        │ Feature Extraction  │
│ - Cleaning        │        │ - Linguistic       │
│ - Tokenization    │        │ - TF-IDF          │
│ - Lemmatization   │        │ - Sentiment       │
└───────┬───────────┘        └──────────┬─────────┘
        │                               │
        └───────────────┬───────────────┘
                        │
                ┌───────▼──────────┐
                │  TAO Optimizer   │
                │  - Training      │
                │  - Classification │
                │  - Confidence    │
                └──────────────────┘
```

---

## 🚀 Installation

### Prerequisites

- **Python**: 3.10 or higher
- **Operating System**: Windows, macOS, or Linux
- **Internet Connection**: Required for News API access
- **News API Key**: Free from [newsapi.org](https://newsapi.org/)

### Step 1: Clone or Download the Project

```bash
# Navigate to the project directory
cd "d:\project\Design a Fake News Detector using TAO optimization for real-time social media monitoring"
```

### Step 2: Create Virtual Environment

```powershell
# Create virtual environment
python -m venv .venv

# Activate virtual environment (Windows)
.venv\Scripts\Activate.ps1

# Activate virtual environment (macOS/Linux)
source .venv/bin/activate
```

### Step 3: Install Dependencies

```powershell
# Install all required packages
pip install -r requirements.txt

# Install additional dependencies
pip install textblob textstat
```

### Step 4: Download NLTK Data

The application will automatically download required NLTK data on first run, but you can also do it manually:

```python
python download_nltk.py
```

---

## ⚙️ Configuration

### Setting Up News API Key

1. **Get Your API Key**
   - Visit [https://newsapi.org/](https://newsapi.org/)
   - Sign up for a free account
   - Copy your API key

2. **Update the API Key**
   
   Open `main.py` and update the API key:
   ```python
   # Line 9 in main.py
   API_KEY = "your_api_key_here"
   ```

   Or update `test_news_api.py`:
   ```python
   # Line 38 in test_news_api.py
   api_key = "your_api_key_here"
   ```

### Optional: Environment Variables

For better security, use environment variables:

```powershell
# Windows
$env:NEWS_API_KEY = "your_api_key_here"

# macOS/Linux
export NEWS_API_KEY="your_api_key_here"
```

Then update the code:
```python
import os
API_KEY = os.getenv('NEWS_API_KEY', 'default_key')
```

---

## 💻 Usage

### Running the Main Application

```powershell
# Activate virtual environment
.venv\Scripts\Activate.ps1

# Run the application
python main.py
```

### Menu Options

When you run the application, you'll see this menu:

```
================================================================================
                    FAKE NEWS DETECTOR WITH TAO OPTIMIZATION
                         Real-Time Social Media Monitoring
================================================================================

MAIN MENU
================================================================================
1. Train/Retrain Model
2. Analyze Recent News Articles
3. Analyze Custom Text
4. Monitor Trending Topics
5. Exit
================================================================================
```

### Option 1: Train/Retrain Model

Trains a new model or retrains an existing one with sample data.

**Steps:**
1. Select option `1`
2. Wait for training to complete (usually 10-30 seconds)
3. Model is saved to `fake_news_model.pkl`

**Output:**
```
Preparing training data...
Preprocessing texts...
Extracting features...
Training TAO model...
Model training completed!
✓ Model saved to: fake_news_model.pkl
```

### Option 2: Analyze Recent News Articles

Fetches live news from News API and analyzes them.

**Steps:**
1. Select option `2`
2. Enter a search query (e.g., "technology", "politics", "climate change")
3. System fetches 5 recent articles
4. Each article is analyzed and results are displayed

**Example:**
```
Enter search query: artificial intelligence

📰 Fetching news articles about 'artificial intelligence'...
✓ Found 5 articles

================================================================================
ARTICLE #1
────────────────────────────────────────────────────────────────────────────────
📌 Title: New AI Breakthrough in Healthcare
🏢 Source: TechNews
📅 Published: 2024-02-09T10:30:00Z
🔗 URL: https://example.com/article...

🔍 Analysis: ✓ REAL NEWS (Confidence: 87.3%)
   • Fake Probability: 12.7%
   • Real Probability: 87.3%
```

### Option 3: Analyze Custom Text

Analyze any text you paste or type.

**Steps:**
1. Select option `3`
2. Paste or type your text
3. Press Enter twice to submit
4. View analysis results

**Example:**
```
Enter the article text to analyze:
Scientists have discovered a revolutionary new technology that can cure 
all diseases instantly with zero side effects.

🔍 Analyzing text...

🚫 CLASSIFICATION: FAKE NEWS
📊 Confidence: 94.2%
   • Fake Probability: 94.2%
   • Real Probability: 5.8%
```

### Option 4: Monitor Trending Topics

Analyzes multiple articles across popular topics.

**Steps:**
1. Select option `4`
2. Choose a topic or select all
3. System analyzes 3 articles per topic
4. Summary statistics are displayed

**Topics Available:**
- Artificial Intelligence
- Climate Change
- Cryptocurrency
- Politics
- Health

### Option 5: Exit

Safely exits the application.

---

## 📁 Project Structure

```
fake-news-detector/
│
├── main.py                      # Main application entry point
├── classification.py            # Fake news classifier implementation
├── data_preprocessing.py        # Text preprocessing utilities
├── feature_extraction.py        # Feature extraction module
├── tao_optimization.py          # TAO algorithm implementation
├── data_collection.py           # News API integration
│
├── test_news_api.py            # API testing script
├── create_model.py             # Model creation script
├── download_nltk.py            # NLTK data downloader
├── setup.py                    # Setup configuration
│
├── requirements.txt            # Python dependencies
├── fake_news_model.pkl         # Saved trained model (generated)
├── README.md                   # This file
│
└── .venv/                      # Virtual environment
    ├── Scripts/
    └── Lib/
```

### File Descriptions

| File | Purpose |
|------|---------|
| `main.py` | Interactive CLI application with menu system |
| `classification.py` | Core classifier with training and prediction |
| `data_preprocessing.py` | Text cleaning, tokenization, lemmatization |
| `feature_extraction.py` | Linguistic and TF-IDF feature extraction |
| `tao_optimization.py` | TAO algorithm for model optimization |
| `data_collection.py` | News API client for fetching articles |
| `test_news_api.py` | Testing script for News API connection |
| `requirements.txt` | All Python package dependencies |

---

## 🔬 Technical Details

### Text Preprocessing Pipeline

1. **Lowercase Conversion** - Normalize text case
2. **URL Removal** - Remove all URLs and links
3. **Mention/Hashtag Removal** - Clean social media artifacts
4. **Special Character Removal** - Keep only letters and spaces
5. **Tokenization** - Split text into words
6. **Stopword Removal** - Remove common words (the, is, at, etc.)
7. **Lemmatization** - Convert words to base form (running → run)

### Feature Extraction

The system extracts **5000+ features** per article:

**Linguistic Features (12):**
- Character count
- Word count
- Sentence count
- Average word length
- Average sentence length
- Capitalization ratio
- Exclamation marks
- Question marks
- Unique word ratio
- Readability score (Flesch)
- Sentiment polarity
- Sentiment subjectivity

**TF-IDF Features (5000+):**
- Unigrams (single words)
- Bigrams (word pairs)
- Weighted by term frequency-inverse document frequency

### TAO Optimization Algorithm

The **Teaching-Adaptive Optimization (TAO)** algorithm combines:
- Random Forest classifier as base learner
- Adaptive hyperparameter tuning
- Confidence-based prediction refinement
- Probabilistic output calibration

**Key Parameters:**
- Estimators: 100 decision trees
- Max Depth: 10 levels
- Min Samples Split: 5 samples
- Min Samples Leaf: 2 samples
- Class Weights: Balanced

### Model Performance

The model provides:
- **Binary Classification**: REAL (0) or FAKE (1)
- **Probability Scores**: 0-100% for each class
- **Confidence Metric**: Overall prediction confidence
- **Feature Importance**: Which features influenced the decision

---

## 🔌 API Reference

### News API Integration

The system uses [News API](https://newsapi.org/) to fetch real-time news.

**Endpoints Used:**
- `/v2/everything` - Search all articles
- `/v2/top-headlines` - Get top headlines

**Parameters:**
- `q`: Search query
- `language`: Article language (default: en)
- `pageSize`: Number of articles (default: 10)
- `sortBy`: Sort order (default: publishedAt)

**Rate Limits (Free Tier):**
- 100 requests per day
- 500 requests per month
- 1 request per second

---

## 🛠️ Troubleshooting

### Common Issues

#### 1. ModuleNotFoundError: No module named 'X'

**Solution:**
```powershell
# Reinstall dependencies
pip install -r requirements.txt
pip install textblob textstat
```

#### 2. NLTK Data Not Found

**Solution:**
```powershell
python download_nltk.py
```

Or manually:
```python
import nltk
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
```

#### 3. News API Error: 401 Unauthorized

**Solution:**
- Verify your API key is correct
- Check if you've exceeded rate limits
- Ensure API key is active at newsapi.org

#### 4. Model Loading Error

**Solution:**
```powershell
# Delete old model and retrain
Remove-Item fake_news_model.pkl
python main.py
# Select option 1 to train new model
```

#### 5. Virtual Environment Not Activating

**Windows PowerShell:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
.venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**
```cmd
.venv\Scripts\activate.bat
```

---

## 📊 Example Use Cases

### Use Case 1: Verify Breaking News

```python
from classification import FakeNewsClassifier

classifier = FakeNewsClassifier(API_KEY)
result = classifier.predict_article(
    title="Breaking: Miracle Cure Discovered",
    content="Scientists claim to have found a cure for all diseases..."
)

print(f"Prediction: {result['prediction']}")
print(f"Confidence: {result['confidence']:.1%}")
```

### Use Case 2: Monitor Social Media Feed

```python
from data_collection import NewsAPICollector
from classification import FakeNewsClassifier

collector = NewsAPICollector(API_KEY)
classifier = FakeNewsClassifier(API_KEY)

# Fetch recent tweets about a topic
articles = collector.search_news("vaccine", page_size=20)

# Analyze all
for article in articles:
    result = classifier.predict_article(
        article['title'], 
        article['content']
    )
    if result['prediction'] == 'FAKE':
        print(f"⚠️ Potential fake news: {article['title']}")
```

### Use Case 3: Batch Analysis

```python
articles = [
    {'title': 'Title 1', 'content': 'Content 1'},
    {'title': 'Title 2', 'content': 'Content 2'},
]

results = classifier.analyze_multiple_articles(articles)
fake_count = sum(1 for r in results if r['prediction'] == 'FAKE')

print(f"Found {fake_count} potentially fake articles")
```

---

## 🧪 Testing

### Test News API Connection

```powershell
python test_news_api.py
```

### Test Model Training

```powershell
python create_model.py
```

### Run Full Application

```powershell
python main.py
```

---

## 📈 Future Enhancements

- [ ] Web interface using Flask/FastAPI
- [ ] Database integration for storing results
- [ ] Support for multiple languages
- [ ] Deep learning models (BERT, GPT)
- [ ] Browser extension for real-time checking
- [ ] Social media API integration (Twitter, Facebook)
- [ ] Visualization dashboard
- [ ] Automated report generation
- [ ] Email alerts for fake news detection

---

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Authors

- **Your Name** - Initial work

---

## 🙏 Acknowledgments

- [News API](https://newsapi.org/) for providing news data
- [scikit-learn](https://scikit-learn.org/) for machine learning tools
- [NLTK](https://www.nltk.org/) for natural language processing
- [TextBlob](https://textblob.readthedocs.io/) for sentiment analysis

---

## 📞 Support

If you encounter any issues or have questions:

1. Check the [Troubleshooting](#troubleshooting) section
2. Search existing issues on GitHub
3. Open a new issue with:
   - Detailed description
   - Steps to reproduce
   - Error messages
   - System information

---

## 📚 Additional Resources

- [News API Documentation](https://newsapi.org/docs)
- [scikit-learn Documentation](https://scikit-learn.org/stable/documentation.html)
- [NLTK Documentation](https://www.nltk.org/)
- [Python Virtual Environments Guide](https://docs.python.org/3/tutorial/venv.html)

---

**Made with ❤️ for combating misinformation**

*Last Updated: February 2026*
#   P r o t o t y p e - A I - P o w e r e d - F a k e - N e w s - D e t e c t i o n - S y s t e m - T A O - O p t i m i z e d  
 