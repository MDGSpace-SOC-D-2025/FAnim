# requests and BeautifulSoup are used for making HTTP requests and parsing HTML content
import requests
from bs4 import BeautifulSoup

def fetch_live_stock_price(ticker: str, exchange: str) -> float:
    # Construct Google Finance URL in format: https://www.google.com/finance/quote/TICKER:EXCHANGE
    # NSE uses "NSE", BSE uses "BOM" as exchange codes
    url = f'https://www.google.com/finance/quote/{ticker}:{exchange}'

    # Headers with User-Agent to mimic real browser and avoid blocking by Google
    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
                    "AppleWebKit/537.36 (KHTML, like Gecko) "
                    "Chrome/120.0.0.0 Safari/537.36"
    }

    # Make HTTP GET request to Google Finance page
    response = requests.get(url, headers=headers)
    # Parse the HTML response content
    soup = BeautifulSoup(response.text, "html.parser")

    # Find the specific div containing live price (Google's CSS class for price display)
    price_div = soup.find("div", class_="YMlKec fxKbKc")  

    if price_div:
        # Extract text from price div, remove ₹ symbol (first character), remove commas, convert to float
        price_text = price_div.text.strip()[1:].replace(",", "")
        print(float(price_text))  # Output the live price as float
    else:
        # Price element not found - could be invalid symbol or Google changed HTML structure
        print("Price element not found")

# Example usage:
# fetch_live_stock_price("500209", "BOM")  
# BSE Reliance (BSE code: 500209)
