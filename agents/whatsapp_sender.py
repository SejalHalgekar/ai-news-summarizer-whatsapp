"""
WhatsApp Sender Agent - Sends news updates to WhatsApp
"""
from crewai import Agent
from langchain_openai import ChatOpenAI
from twilio.rest import Client
from typing import List, Dict
import config

class WhatsAppSenderAgent:
    """Agent responsible for sending news to WhatsApp"""
    
    def __init__(self):
        self.llm = ChatOpenAI(
            model=config.OPENAI_MODEL,
            temperature=0.3,
            openai_api_key=config.OPENAI_API_KEY
        )
        
        self.agent = Agent(
            role='WhatsApp Messenger',
            goal='Deliver news updates to the user via WhatsApp in a clear, readable format',
            backstory="""You are a professional communication specialist who excels at
            formatting information for mobile messaging. You ensure messages are clear,
            well-formatted, and easy to read on WhatsApp.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )
        
        # Initialize Twilio client
        if config.TWILIO_ACCOUNT_SID and config.TWILIO_AUTH_TOKEN:
            self.client = Client(config.TWILIO_ACCOUNT_SID, config.TWILIO_AUTH_TOKEN)
        else:
            self.client = None
            print("Warning: Twilio credentials not configured. WhatsApp sending will be disabled.")
    
    def format_message(self, articles: List[Dict]) -> str:
        """Format articles into a WhatsApp-friendly message"""
        if not articles:
            return "No news updates available at this time."
        
        message = "📰 *Daily News Update*\n\n"
        
        for i, article in enumerate(articles, 1):
            title = article.get('title', 'No title')
            summary = article.get('final_summary', article.get('summary', 'No summary'))
            link = article.get('link', '')
            
            message += f"*{i}. {title}*\n"
            message += f"{summary}\n"
            if link:
                message += f"🔗 {link}\n"
            message += "\n"
        
        message += "---\nStay informed! 📱"
        
        return message
    
    def send_whatsapp(self, message: str) -> bool:
        """Send message via WhatsApp using Twilio"""
        if not self.client:
            print("Twilio client not initialized. Message would be:")
            print(message)
            return False
        
        try:
            message_obj = self.client.messages.create(
                body=message,
                from_=config.TWILIO_WHATSAPP_FROM,
                to=config.TWILIO_WHATSAPP_TO
            )
            print(f"Message sent successfully! SID: {message_obj.sid}")
            return True
        except Exception as e:
            print(f"Error sending WhatsApp message: {e}")
            return False
    
    def send_news(self, articles: List[Dict]) -> bool:
        """Format and send news articles to WhatsApp"""
        message = self.format_message(articles)
        return self.send_whatsapp(message)

