import requests

def test_news_api(api_key, query):
    """Test News API connection and response"""
    url = f"https://newsapi.org/v2/everything?q={query}&apiKey={api_key}&pageSize=5"
    
    print(f"Testing News API with query: '{query}'")
    print(f"URL: {url}")
    
    try:
        response = requests.get(url)
        print(f"Status Code: {response.status_code}")
        
        if response.status_code == 200:
            data = response.json()
            print(f"Total Results: {data.get('totalResults', 0)}")
            print(f"Articles Found: {len(data.get('articles', []))}")
            
            articles = data.get('articles', [])
            for i, article in enumerate(articles):
                print(f"\n--- Article {i+1} ---")
                print(f"Title: {article.get('title', 'No title')}")
                print(f"Source: {article.get('source', {}).get('name', 'Unknown')}")
                print(f"URL: {article.get('url', 'No URL')}")
                print(f"Description: {article.get('description', 'No description')[:100]}...")
                
            return data
        else:
            print(f"Error: {response.status_code}")
            print(f"Response: {response.text}")
            return None
            
    except Exception as e:
        print(f"Exception occurred: {e}")
        return None

# Test with your API key
api_key = "606c251fc4fe4f50a493e5118d754dc4"
test_news_api(api_key, "artificial intelligence")