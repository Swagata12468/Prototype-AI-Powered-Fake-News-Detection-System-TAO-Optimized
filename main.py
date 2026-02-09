"""
Fake News Detector using TAO Optimization
Main entry point for real-time social media monitoring
"""

import os
import sys
from datetime import datetime
from data_collection import NewsAPICollector
from classification import FakeNewsClassifier

# News API Key
API_KEY = "606c251fc4fe4f50a493e5118d754dc4"

def print_banner():
    """Display application banner"""
    print("=" * 80)
    print(" " * 20 + "FAKE NEWS DETECTOR WITH TAO OPTIMIZATION")
    print(" " * 25 + "Real-Time Social Media Monitoring")
    print("=" * 80)
    print()

def print_menu():
    """Display main menu"""
    print("\n" + "=" * 80)
    print("MAIN MENU")
    print("=" * 80)
    print("1. Train/Retrain Model")
    print("2. Analyze Recent News Articles")
    print("3. Analyze Custom Text")
    print("4. Monitor Trending Topics")
    print("5. Exit")
    print("=" * 80)
    return input("Select an option (1-5): ").strip()

def train_model():
    """Train or retrain the fake news detection model"""
    print("\n" + "-" * 80)
    print("TRAINING MODEL")
    print("-" * 80)
    
    classifier = FakeNewsClassifier(API_KEY)
    classifier.train_model()
    
    print("\n✓ Model training completed successfully!")
    print(f"✓ Model saved to: fake_news_model.pkl")
    input("\nPress Enter to continue...")

def analyze_news_articles():
    """Fetch and analyze recent news articles"""
    print("\n" + "-" * 80)
    print("ANALYZE RECENT NEWS ARTICLES")
    print("-" * 80)
    
    # Get search query
    query = input("Enter search query (e.g., 'technology', 'politics'): ").strip()
    if not query:
        query = "breaking news"
    
    # Collect news
    print(f"\n📰 Fetching news articles about '{query}'...")
    collector = NewsAPICollector(API_KEY)
    articles = collector.search_news(query, page_size=5)
    
    if not articles:
        print("❌ No articles found or API error occurred.")
        input("\nPress Enter to continue...")
        return
    
    print(f"✓ Found {len(articles)} articles\n")
    
    # Initialize classifier
    classifier = FakeNewsClassifier(API_KEY)
    
    # Check if model exists
    if not os.path.exists('fake_news_model.pkl'):
        print("⚠ No trained model found. Training new model first...")
        classifier.train_model()
    
    # Analyze each article
    print("\n" + "=" * 80)
    print("ANALYSIS RESULTS")
    print("=" * 80)
    
    for i, article in enumerate(articles, 1):
        print(f"\n{'─' * 80}")
        print(f"ARTICLE #{i}")
        print(f"{'─' * 80}")
        print(f"📌 Title: {article['title']}")
        print(f"🏢 Source: {article['source']}")
        print(f"📅 Published: {article['published_at']}")
        print(f"🔗 URL: {article['url'][:60]}...")
        
        # Analyze
        result = classifier.predict_article(article['title'], article['content'])
        
        # Display result
        prediction = result['prediction']
        confidence = result['confidence']
        
        # Color-coded result
        if prediction == 'FAKE':
            status = f"🚫 FAKE NEWS (Confidence: {confidence:.1%})"
        else:
            status = f"✓ REAL NEWS (Confidence: {confidence:.1%})"
        
        print(f"\n🔍 Analysis: {status}")
        print(f"   • Fake Probability: {result['fake_probability']:.1%}")
        print(f"   • Real Probability: {result['real_probability']:.1%}")
    
    print("\n" + "=" * 80)
    input("\nPress Enter to continue...")

def analyze_custom_text():
    """Analyze custom text input by user"""
    print("\n" + "-" * 80)
    print("ANALYZE CUSTOM TEXT")
    print("-" * 80)
    
    print("\nEnter the article text to analyze:")
    print("(You can paste text directly. Press Enter twice when done)")
    
    lines = []
    empty_count = 0
    while empty_count < 2:
        line = input()
        if not line:
            empty_count += 1
        else:
            empty_count = 0
            lines.append(line)
    
    text = ' '.join(lines).strip()
    
    if not text:
        print("❌ No text provided.")
        input("\nPress Enter to continue...")
        return
    
    # Initialize classifier
    classifier = FakeNewsClassifier(API_KEY)
    
    # Check if model exists
    if not os.path.exists('fake_news_model.pkl'):
        print("\n⚠ No trained model found. Training new model first...")
        classifier.train_model()
    
    # Analyze
    print("\n🔍 Analyzing text...")
    result = classifier.predict_article("Custom Text", text)
    
    # Display result
    print("\n" + "=" * 80)
    print("ANALYSIS RESULT")
    print("=" * 80)
    
    prediction = result['prediction']
    confidence = result['confidence']
    
    if prediction == 'FAKE':
        print(f"\n🚫 CLASSIFICATION: FAKE NEWS")
    else:
        print(f"\n✓ CLASSIFICATION: REAL NEWS")
    
    print(f"\n📊 Confidence: {confidence:.1%}")
    print(f"   • Fake Probability: {result['fake_probability']:.1%}")
    print(f"   • Real Probability: {result['real_probability']:.1%}")
    print("=" * 80)
    
    input("\nPress Enter to continue...")

def monitor_trending_topics():
    """Monitor and analyze trending topics"""
    print("\n" + "-" * 80)
    print("MONITOR TRENDING TOPICS")
    print("-" * 80)
    
    topics = [
        "artificial intelligence",
        "climate change",
        "cryptocurrency",
        "politics",
        "health"
    ]
    
    print("\n📊 Monitoring trending topics:")
    for i, topic in enumerate(topics, 1):
        print(f"{i}. {topic.title()}")
    
    choice = input("\nSelect a topic (1-5) or press Enter for all: ").strip()
    
    if choice.isdigit() and 1 <= int(choice) <= 5:
        selected_topics = [topics[int(choice) - 1]]
    else:
        selected_topics = topics
    
    # Collect and analyze
    collector = NewsAPICollector(API_KEY)
    classifier = FakeNewsClassifier(API_KEY)
    
    # Check if model exists
    if not os.path.exists('fake_news_model.pkl'):
        print("\n⚠ No trained model found. Training new model first...")
        classifier.train_model()
    
    print("\n" + "=" * 80)
    print("TRENDING TOPICS ANALYSIS")
    print("=" * 80)
    
    for topic in selected_topics:
        print(f"\n{'─' * 80}")
        print(f"📌 TOPIC: {topic.upper()}")
        print(f"{'─' * 80}")
        
        articles = collector.search_news(topic, page_size=3)
        
        if not articles:
            print("❌ No articles found for this topic")
            continue
        
        fake_count = 0
        real_count = 0
        
        for article in articles:
            result = classifier.predict_article(article['title'], article['content'])
            
            if result['prediction'] == 'FAKE':
                fake_count += 1
                status = "🚫 FAKE"
            else:
                real_count += 1
                status = "✓ REAL"
            
            print(f"\n  {status} - {article['title'][:60]}...")
            print(f"           Source: {article['source']} | Confidence: {result['confidence']:.1%}")
        
        print(f"\n📊 Summary: {real_count} Real, {fake_count} Fake")
    
    print("\n" + "=" * 80)
    input("\nPress Enter to continue...")

def main():
    """Main application loop"""
    print_banner()
    
    while True:
        choice = print_menu()
        
        if choice == '1':
            train_model()
        elif choice == '2':
            analyze_news_articles()
        elif choice == '3':
            analyze_custom_text()
        elif choice == '4':
            monitor_trending_topics()
        elif choice == '5':
            print("\n👋 Thank you for using Fake News Detector!")
            print("=" * 80)
            sys.exit(0)
        else:
            print("\n❌ Invalid option. Please select 1-5.")
            input("Press Enter to continue...")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n👋 Application terminated by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ An error occurred: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
