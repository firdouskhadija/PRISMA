import finnhub
import os
from dotenv import load_dotenv

load_dotenv()

import time
from datetime import datetime
import pandas as pd

class FinnhubClient:
    def __init__(self, api_key=None):
        """
        Initialize the Finnhub client.
        If api_key is None, it tries to read from FINNHUB_API_KEY env variable.
        """
        self.api_key = api_key or os.getenv("FINNHUB_API_KEY")
        if not self.api_key:
            # Fallback for demonstration/mocking if no key provided
            # In production, this should likely raise an error or warn
            print("Warning: No Finnhub API key provided. Some features may fail.")
            self.client = None
        else:
            self.client = finnhub.Client(api_key=self.api_key)

    def get_news(self, category='general'):
        """
        Fetch general market news.
        """
        if not self.client:
            return []
        
        try:
            # Finnhub 'general' news
            return self.client.general_news(category, min_id=0)
        except Exception as e:
            print(f"Error fetching news: {e}")
            return []

    def get_company_news(self, symbol, start_date, end_date):
        """
        Fetch company specific news.
        """
        if not self.client:
            return []

        try:
            return self.client.company_news(symbol, _from=start_date, to=end_date)
        except Exception as e:
            print(f"Error fetching company news for {symbol}: {e}")
            return []

    def get_quote(self, symbol):
        """
        Fetch real-time quote data for a symbol.
        """
        if not self.client:
            return None
        
        try:
            return self.client.quote(symbol)
        except Exception as e:
            print(f"Error fetching quote for {symbol}: {e}")
            return None

if __name__ == "__main__":
    # Test
    client = FinnhubClient()
    news = client.get_news()
    print(f"Fetched {len(news)} news items.")
