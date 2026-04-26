import config as config
import google.genai as genai

def analyze_with_gemini(scraped_text):
    """2. Pass the scraped data to Gemini with automatic model fallback and Zcube formatting."""
    print("[2/4] Analyzing data with Gemini AI...")
    
    client = genai.Client(api_key=config.GEMINI_API_KEY)
    
    prompt = f"""
    You are a Business Intelligence AI for 'Zcube Designs', a luxury interior design firm. 
    Review these recent headlines:
    {scraped_text}
    
    Provide a 3-bullet point summary of market trends. You MUST format your output exactly like this:
    *Bullish Trend:* [Insert positive luxury/real estate trend]
    *Market Shift:* [Insert neutral or changing market dynamic]
    *Risk Factor:* [Insert contractor issue or supply chain risk]
    """
    
    models_to_try = [
        'gemini-2.5-flash',
        'gemini-2.5-flash-lite',
        'gemini-2.0-flash',
        'gemini-flash-latest'
    ]
    
    final_response_text = None
    
    for model_name in models_to_try:
        try:
            print(f"-> Attempting request with: {model_name}...")
            
            response = client.models.generate_content(
                model=model_name,
                contents=prompt
            )
            
            print(f"Success using {model_name}!")
            final_response_text = response.text
            break
            
        except Exception as e:
            print(f"Failed with {model_name} (Error: {e}). Trying next model...")
            continue 
            
    if not final_response_text:
        print("CRITICAL: All AI models failed.")
        return "Market intelligence temporarily unavailable due to API limits."
        
    formatted_message = f""" *Zcube Market Intelligence Report* 

*Key Insights:*
{final_response_text.strip()}

_End of Report_"""

    return formatted_message
    
    
