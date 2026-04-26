import config as config
import requests
import json
from twilio.rest import Client

def push_notification(analysis_text, source, user_phone):
    """Routes the AI output back to the platform that requested it."""
    
    formatted_message = f"*Automated Intelligence Update:*\n\n{analysis_text}"
    
    if source == "slack":
        print("-> Routing output to Slack...")
        payload = {"text": formatted_message}
        requests.post(config.SLACK_WEBHOOK_URL, data=json.dumps(payload), headers={'Content-Type': 'application/json'})
        
    elif source == "whatsapp":
        print("-> Routing output to WhatsApp...")
        client = Client(config.TWILIO_ACCOUNT_SID, config.TWILIO_AUTH_TOKEN)
        message = client.messages.create(
            from_=config.TWILIO_WHATSAPP_NUMBER,
            body=formatted_message,
            to=user_phone
        )
        print(f"WhatsApp message sent! SID: {message.sid}")