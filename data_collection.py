import requests
from datetime import datetime
import time

class NewsAPICollector:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://newsapi.org/v2/"
        
    def search_news(self, query, language='en', page_size=10):
        """
        Search news articles using News API
        """
        try:
            url = f"{self.base_url}everything"
            params = {
                'q': query,
                'language': language,
                'pageSize': page_size,
                'apiKey': self.api_key,
                'sortBy': 'publishedAt'
            }
            
            response = requests.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                articles = data.get('articles', [])
                return self._format_articles(articles)
            else:
                print(f"Error: {response.status_code} - {response.text}")
                return []
                
        except Exception as e:
            print(f"Error fetching news: {str(e)}")
            return []
    
    def _format_articles(self, articles):
        """
        Format articles into standardized structure
        """
        formatted_articles = []
        for article in articles:
            formatted_article = {
                'title': article.get('title', ''),
                'content': article.get('description', '') or article.get('content', ''),
                'url': article.get('url', ''),
                'source': article.get('source', {}).get('name', ''),
                'published_at': article.get('publishedAt', ''),
                'author': article.get('author', ''),
                'url_to_image': article.get('urlToImage', '')
            }
            formatted_articles.append(formatted_article)
        
        return formatted_articles
    
    def get_top_headlines(self, category='general', country='us', page_size=10):
        """
        Get top headlines from News API
        """
        try:
            url = f"{self.base_url}top-headlines"
            params = {
                'category': category,
                'country': country,
                'pageSize': page_size,
                'apiKey': self.api_key
            }
            
            response = requests.get(url, params=params, timeout=10)
            
            if response.status_code == 200:
                data = response.json()
                articles = data.get('articles', [])
                return self._format_articles(articles)
            else:
                print(f"Error: {response.status_code} - {response.text}")
                return []
                
        except Exception as e:
            print(f"Error fetching headlines: {str(e)}")
            return []