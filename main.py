import geminiAgent as geminiAgent
import scraper as scraper
import slackHook as slackHook
import repo as repo


if __name__ == "__main__":
    print("Starting AI Agent Workflow...\n")

    raw_data = scraper.scrape_market_news()
    ai_insight = geminiAgent.analyze_with_gemini(raw_data)
    slackHook.push_notification(ai_insight, "slack", "")
    repo.save_to_database(raw_data, ai_insight)
    
    print("\nWorkflow Complete.")