"""
News Fetcher Agent - Fetches latest news from various sources
"""
from crewai import Agent
from langchain_openai import ChatOpenAI
import feedparser
import requests
from bs4 import BeautifulSoup
from typing import List, Dict
import config

class NewsFetcherAgent:
    """Agent responsible for fetching news from multiple sources"""
    
    def __init__(self):
        self.llm = ChatOpenAI(
            model=config.OPENAI_MODEL,
            temperature=0.7,
            openai_api_key=config.OPENAI_API_KEY
        )
        
        self.agent = Agent(
            role='News Fetcher',
            goal='Fetch the latest news articles from multiple reliable sources',
            backstory="""You are an expert news researcher with access to multiple news sources.
            Your job is to gather the most recent and relevant news articles from RSS feeds,
            news APIs, and web scraping. You prioritize accuracy and timeliness.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )
    
    def fetch_from_rss(self, rss_url: str) -> List[Dict]:
        """Fetch news from an RSS feed"""
        try:
            feed = feedparser.parse(rss_url)
            articles = []
            
            for entry in feed.entries[:10]:  # Get top 10 from each source
                articles.append({
                    'title': entry.get('title', ''),
                    'link': entry.get('link', ''),
                    'summary': entry.get('summary', ''),
                    'published': entry.get('published', ''),
                    'source': rss_url
                })
            
            return articles
        except Exception as e:
            print(f"Error fetching from RSS {rss_url}: {e}")
            return []
    
    def fetch_from_news_api(self) -> List[Dict]:
        """Fetch news from News API (if API key is available)"""
        if not config.NEWS_API_KEY:
            return []
        
        try:
            url = f"https://newsapi.org/v2/top-headlines?apiKey={config.NEWS_API_KEY}&category=technology&pageSize=10"
            response = requests.get(url)
            data = response.json()
            
            articles = []
            for article in data.get('articles', []):
                articles.append({
                    'title': article.get('title', ''),
                    'link': article.get('url', ''),
                    'summary': article.get('description', ''),
                    'published': article.get('publishedAt', ''),
                    'source': 'News API'
                })
            
            return articles
        except Exception as e:
            print(f"Error fetching from News API: {e}")
            return []
    
    def fetch_all_news(self) -> List[Dict]:
        """Fetch news from all configured sources"""
        all_articles = []
        
        # Fetch from RSS feeds
        for rss_url in config.NEWS_SOURCES:
            articles = self.fetch_from_rss(rss_url)
            all_articles.extend(articles)
        
        # Fetch from News API if available
        api_articles = self.fetch_from_news_api()
        all_articles.extend(api_articles)
        
        # Remove duplicates based on title
        seen_titles = set()
        unique_articles = []
        for article in all_articles:
            title_lower = article['title'].lower()
            if title_lower not in seen_titles and article['title']:
                seen_titles.add(title_lower)
                unique_articles.append(article)
        
        return unique_articles

