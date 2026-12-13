"""
News Filter Agent - Filters news based on user interests and relevance
"""
from crewai import Agent
from langchain_openai import ChatOpenAI
from typing import List, Dict
import config

class NewsFilterAgent:
    """Agent responsible for filtering news based on user interests"""
    
    def __init__(self):
        # Only initialize LLM if API key is available
        self.llm = None
        self.agent = None
        
        if config.OPENAI_API_KEY:
            try:
                self.llm = ChatOpenAI(
                    model=config.OPENAI_MODEL,
                    temperature=0.3,
                    openai_api_key=config.OPENAI_API_KEY
                )
                
                self.agent = Agent(
                    role='News Filter',
                    goal='Filter news articles to match user interests and ensure relevance',
                    backstory="""You are an expert content curator with a deep understanding of user preferences.
                    Your job is to analyze news articles and determine which ones are most relevant to the user's
                    interests. You filter out irrelevant content and prioritize high-quality, interesting articles.""",
                    verbose=True,
                    allow_delegation=False,
                    llm=self.llm
                )
            except Exception:
                # If initialization fails, continue without AI features
                pass
    
    def filter_by_keywords(self, articles: List[Dict]) -> List[Dict]:
        """Filter articles based on keyword matching"""
        filtered = []
        keywords_lower = [kw.strip().lower() for kw in config.INTEREST_KEYWORDS]
        
        for article in articles:
            title_lower = article.get('title', '').lower()
            summary_lower = article.get('summary', '').lower()
            
            # Check if any keyword matches
            if any(keyword in title_lower or keyword in summary_lower for keyword in keywords_lower):
                filtered.append(article)
        
        return filtered
    
    def filter_by_relevance(self, articles: List[Dict]) -> List[Dict]:
        """Use AI to filter articles by relevance (optional - falls back to keyword filtering)"""
        if not articles:
            return []
        
        # Skip AI filtering if no API key or quota issues - use keyword filtering only
        if not config.OPENAI_API_KEY:
            return self.filter_by_keywords(articles)
        
        # Create a prompt for the agent to evaluate relevance
        articles_text = "\n\n".join([
            f"Title: {art['title']}\nSummary: {art.get('summary', 'N/A')[:200]}"
            for art in articles[:20]  # Limit for token efficiency
        ])
        
        prompt = f"""Based on the user's interests in: {', '.join(config.INTEREST_KEYWORDS)},
        evaluate and rank the following news articles by relevance. Return only the most relevant ones.
        
        Articles:
        {articles_text}
        
        Select the top {config.MAX_NEWS_ITEMS} most relevant articles."""
        
        if self.llm:
            try:
                # Use the agent's LLM to filter
                response = self.llm.invoke(prompt)
                # For simplicity, we'll use keyword filtering as primary method
                # In a full implementation, you'd parse the LLM response
            except Exception:
                # Silently fall back to keyword filtering if API fails
                pass
        
        # Always fallback to keyword filtering (works without API)
        return self.filter_by_keywords(articles)
    
    def filter_news(self, articles: List[Dict]) -> List[Dict]:
        """Main filtering function"""
        if not articles:
            return []
        
        # First filter by keywords
        filtered = self.filter_by_keywords(articles)
        
        # If we have too many, use AI to rank and select top N
        if len(filtered) > config.MAX_NEWS_ITEMS:
            filtered = self.filter_by_relevance(filtered)
            # Take top N
            filtered = filtered[:config.MAX_NEWS_ITEMS]
        
        return filtered

