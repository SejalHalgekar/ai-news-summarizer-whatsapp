"""
Configuration file for the AI News Agent System
"""
import os
from dotenv import load_dotenv

load_dotenv()

# OpenAI Configuration
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = "gpt-3.5-turbo"  # Using GPT-3.5-turbo (more accessible and cost-effective)

# Twilio WhatsApp Configuration
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_WHATSAPP_FROM = os.getenv("TWILIO_WHATSAPP_FROM", "whatsapp:+14155238886")
TWILIO_WHATSAPP_TO = os.getenv("TWILIO_WHATSAPP_TO")

# News Configuration
NEWS_API_KEY = os.getenv("NEWS_API_KEY", "")
INTEREST_KEYWORDS = os.getenv("INTEREST_KEYWORDS", "AI,technology,innovation").split(",")
MAX_NEWS_ITEMS = int(os.getenv("MAX_NEWS_ITEMS", "5"))

# News Sources
NEWS_SOURCES = [
    "https://news.ycombinator.com/rss",
    "https://rss.cnn.com/rss/edition.rss",
    "https://feeds.bbci.co.uk/news/technology/rss.xml"
]

