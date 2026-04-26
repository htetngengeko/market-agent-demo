from fastapi import FastAPI, HTTPException, BackgroundTasks, Form, Request
import geminiAgent as geminiAgent
import scraper as scraper
import slackHook as slackHook
import repo as repo
import sqlite3

app = FastAPI(title="Investment Intelligence API")

# def execute_full_pipeline(source, user_phone=None):
#     """Wrapper function now accepts the source and phone number."""
#     print(f"Executing pipeline triggered by {source}...")
#     try:
#         raw_data = scraper.scrape_market_news()
#         ai_insight = geminiAgent.analyze_with_gemini(raw_data)
#         repo.save_to_database(raw_data, ai_insight)
        
#         # Pass the source and phone number to the router
#         slackHook.push_notification(ai_insight, source, user_phone)
#         print("Pipeline execution complete.")
#     except Exception as e:
#         print(f"Pipeline failed: {e}")

def execute_full_pipeline(source, user_phone=None):
    """Wrapper function with Circuit Breaker error handling."""
    print(f"Executing pipeline triggered by {source}...")
    try:
        raw_data = scraper.scrape_market_news()
        
        ai_insight = geminiAgent.analyze_with_gemini(raw_data)
        

        repo.save_to_database(raw_data, ai_insight)
        slackHook.push_notification(ai_insight, source, user_phone)
        print("Pipeline execution complete.")
        
    except Exception as e:
        print(f" Pipeline failed: {e}")
        
        error_msg = "*System Alert:* The Zcube AI engine is currently experiencing high traffic or API limits. Please try typing 'start' again in a few minutes."
        
        slackHook.push_notification(error_msg, source, user_phone)

@app.get("/")
def health_check():
    return {"status": "Active", "service": "Investment Intelligence API"}

@app.get("/api/v1/intelligence")
def get_all_intelligence():
    try:
        conn = sqlite3.connect('market_intelligence.db')
        
        conn.row_factory = sqlite3.Row 
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM intelligence_logs ORDER BY timestamp DESC')
        records = cursor.fetchall()
        conn.close()
        
        data = [dict(row) for row in records]
        
        return {
            "status": "success",
            "total_records": len(data),
            "data": data
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/api/v1/generate-intelligence")
def trigger_workflow():
    try:
        raw_data = scraper.scrape_market_news()
        ai_insight = geminiAgent.analyze_with_gemini(raw_data)
        slackHook.push_to_slack(ai_insight)
        repo.save_to_database(raw_data, ai_insight)
        
        return {
            "status": "success",
            "message": "Workflow executed and saved to database.",
            "data": {
                "raw_headlines": raw_data.split('\n'),
                "ai_summary": ai_insight
            }
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@app.post("/slack/command")
async def slack_slash_command(background_tasks: BackgroundTasks, text: str = Form(...)):
    if text.strip().lower() == "start":
        background_tasks.add_task(execute_full_pipeline, "slack")
        return {
            "response_type": "in_channel",
            "text": "*Command received.* Generating intelligence..."
        }
    return {"text": "Unknown command."}

@app.post("/whatsapp/command")
async def whatsapp_incoming(background_tasks: BackgroundTasks, Body: str = Form(...), From: str = Form(...)):
    if "start" in Body.strip().lower():
        background_tasks.add_task(execute_full_pipeline, "whatsapp", From)
        return {"status": "Processing"}