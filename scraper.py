import config as config
from bs4 import BeautifulSoup
import requests

def scrape_market_news():
    """Scrapes the top 5 headlines from Hacker News as a proxy for tech/market data."""
    print("[1/4] Scraping latest market data...")
    url = config.SCRAPE_WEB_URL
    
    headers = {'User-Agent': 'Mozilla/5.0'}
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, 'html.parser')
    
    headlines = []
    # Find the top 5 article titles
    for item in soup.find_all('tr', class_='athing', limit=5):
        title = item.find('span', class_='titleline').text
        headlines.append(title)
        
    return "\n".join(headlines)