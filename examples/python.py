import os

from crawlora_yahoo_finance import YahooFinanceClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with YahooFinanceClient(api_key=api_key) as client:
    calendars = client.calendars()
    print('calendars', calendars)
    industries = client.industries()
    print('industries', industries)
