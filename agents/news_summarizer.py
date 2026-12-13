"""
News Summarizer Agent - Summarizes news articles for concise delivery
"""
from crewai import Agent
from langchain_openai import ChatOpenAI
from typing import List, Dict
import config

class NewsSummarizerAgent:
    """Agent responsible for summarizing news articles"""
    
    def __init__(self):
        # Only initialize LLM if API key is available
        self.llm = None
        self.agent = None
        
        if config.OPENAI_API_KEY:
            try:
                self.llm = ChatOpenAI(
                    model=config.OPENAI_MODEL,
                    temperature=0.5,
                    openai_api_key=config.OPENAI_API_KEY
                )
                
                self.agent = Agent(
                    role='News Summarizer',
                    goal='Create concise, informative summaries of news articles',
                    backstory="""You are an expert journalist and content writer with the ability to
                    distill complex information into clear, concise summaries. Your summaries are
                    always accurate, engaging, and easy to understand.""",
                    verbose=True,
                    allow_delegation=False,
                    llm=self.llm
                )
            except Exception:
                # If initialization fails, continue without AI features
                pass
    
    def summarize_article(self, article: Dict) -> str:
        """Summarize a single article"""
        title = article.get('title', '')
        summary = article.get('summary', '')
        link = article.get('link', '')
        
        # If summary already exists, use it (RSS feeds often provide summaries)
        if summary:
            # If summary is reasonable length, use it directly
            if len(summary) <= 300:
                return summary
            # If too long, truncate it
            else:
                return summary[:250] + "..."
        
        # Only try AI summarization if we have LLM initialized and no existing summary
        if not self.llm:
            return summary[:200] if summary else title  # Fallback if no AI available
        
        # Create a prompt for summarization
        prompt = f"""Summarize the following news article in 2-3 sentences. 
        Be concise and highlight the key points.
        
        Title: {title}
        Content: {summary[:500] if summary else 'No content available'}
        
        Summary:"""
        
        try:
            response = self.llm.invoke(prompt)
            return response.content.strip()
        except Exception:
            # Silently fall back to existing summary or title
            return summary[:200] if summary else title
    
    def summarize_all(self, articles: List[Dict]) -> List[Dict]:
        """Summarize all articles"""
        summarized = []
        
        for article in articles:
            summary = self.summarize_article(article)
            article['final_summary'] = summary
            summarized.append(article)
        
        return summarized

