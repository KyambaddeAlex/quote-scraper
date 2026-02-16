import requests
from bs4 import BeautifulSoup
import csv
import time
from urllib.parse import urljoin

# Configuration
BASE_URL = "https://quotes.toscrape.com/"  # Replace with your target URL
OUTPUT_FILE = "quotes.csv"
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
}

# CSS selectors - CUSTOMIZE THESE for your target website
QOUTE_SELECTOR = ".quote"  # Container for each quote
NAME_SELECTOR = ".text"  # quote name element
ADDRESS_SELECTOR = ".author"  # Address element


def fetch_page(url):
    """Fetch webpage content with error handling."""
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Error fetching {url}: {e}")
        return None


def parse_quotes(html):
    """Parse HTML and extract quote information."""
    soup = BeautifulSoup(html, 'html.parser')
    quotes = []
    
    # Find all quote containers
    quote_elements = soup.select(QOUTE_SELECTOR)
    print(f"Found {len(quote_elements)} quotes")
    
    for quote in quote_elements:
        try:
            # Extract name and address
            name_elem = quote.select_one(NAME_SELECTOR)
            address_elem = quote.select_one(ADDRESS_SELECTOR)
            
            name = name_elem.get_text(strip=True) if name_elem else "N/A"
            address = address_elem.get_text(strip=True) if address_elem else "N/A"
            
            quotes.append({
                'name': name,
                'address': address
            })
        except Exception as e:
            print(f"Error parsing shop element: {e}")
            continue
    
    return quotes


def save_to_csv(quotes, filename):
    """Save quote data to CSV file."""
    if not quotes:
        print("No quotes to save!")
        return
    
    try:
        with open(filename, 'w', newline='', encoding='utf-8') as csvfile:
            fieldnames = ['quote', 'author']
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            
            writer.writeheader()
            for quote in quotes:
                writer.writerow({
                    'quote': quote['name'],
                    'author': quote['address']
                })
        
        print(f"✓ Successfully saved {len(quotes)} quotes to {filename}")
    except Exception as e:
        print(f"Error saving to CSV: {e}")


def main():
    """Main scraping workflow."""
    print(f"Starting scraper for: {BASE_URL}")
    
    # Fetch the page
    html = fetch_page(BASE_URL)
    if not html:
        print("Failed to fetch page. Exiting.")
        return
    
    # Parse quotes
    quotes = parse_quotes(html)
    
    # Save to CSV
    save_to_csv(quotes, OUTPUT_FILE)


if __name__ == "__main__":
    main()
