"""
"""
Main orchestrator for the AI News Agent Team
This script coordinates all agents to fetch, filter, summarize, and send news
"""
from agents.news_fetcher import NewsFetcherAgent
from agents.news_filter import NewsFilterAgent
from agents.news_summarizer import NewsSummarizerAgent
from agents.whatsapp_sender import WhatsAppSenderAgent
import config

def main():
    """Main function to orchestrate the agent team"""
    print("🤖 Starting AI News Agent Team...")
    print("=" * 50)
    
    # Initialize all agents
    print("\n📡 Initializing News Fetcher Agent...")
    fetcher = NewsFetcherAgent()
    
    print("🔍 Initializing News Filter Agent...")
    filter_agent = NewsFilterAgent()
    
    print("✍️  Initializing News Summarizer Agent...")
    summarizer = NewsSummarizerAgent()
    
    print("📱 Initializing WhatsApp Sender Agent...")
    sender = WhatsAppSenderAgent()
    
    # Step 1: Fetch news
    print("\n" + "=" * 50)
    print("STEP 1: Fetching latest news...")
    print("=" * 50)
    all_articles = fetcher.fetch_all_news()
    print(f"✅ Fetched {len(all_articles)} articles from various sources")
    
    if not all_articles:
        print("❌ No articles found. Exiting.")
        return
    
    # Step 2: Filter news
    print("\n" + "=" * 50)
    print("STEP 2: Filtering news based on your interests...")
    print(f"Interests: {', '.join(config.INTEREST_KEYWORDS)}")
    print("=" * 50)
    filtered_articles = filter_agent.filter_news(all_articles)
    print(f"✅ Filtered to {len(filtered_articles)} relevant articles")
    
    if not filtered_articles:
        print("❌ No relevant articles found after filtering. Exiting.")
        return
    
    # Step 3: Summarize news
    print("\n" + "=" * 50)
    print("STEP 3: Summarizing articles...")
    print("=" * 50)
    summarized_articles = summarizer.summarize_all(filtered_articles)
    print(f"✅ Summarized {len(summarized_articles)} articles")
    
    # Step 4: Send to WhatsApp
    print("\n" + "=" * 50)
    print("STEP 4: Sending news to WhatsApp...")
    print("=" * 50)
    success = sender.send_news(summarized_articles)
    
    if success:
        print("✅ News successfully sent to WhatsApp!")
    else:
        print("⚠️  News prepared but not sent (check Twilio configuration)")
        print("\nPrepared message preview:")
        message = sender.format_message(summarized_articles)
        print(message[:500] + "..." if len(message) > 500 else message)
    
    print("\n" + "=" * 50)
    print("🎉 Process completed!")
    print("=" * 50)

if __name__ == "__main__":
    main()

