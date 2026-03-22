# ────────────────────────────────────────────────
#   Web Scraper - Extract News Headlines & Links
#   Requirements: requests, beautifulsoup4, pandas
# ────────────────────────────────────────────────

import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime
import os

# ─── Configuration ────────────────────────────────────────
URL = "https://www.hindustantimes.com/india-news"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
                  "(KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

OUTPUT_FILE = "news_headlines.csv"

# ─── Functions ─────────────────────────────────────────────

def get_page_content(url):
    """Fetch HTML content from the target URL"""
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()           # Raise exception for bad status codes
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Error fetching page: {e}")
        return None


def parse_headlines(html_content):
    """Parse HTML and extract headlines + links"""
    if not html_content:
        return []

    soup = BeautifulSoup(html_content, "html.parser")
    
    # You may need to update these selectors if website structure changes
    # Current selectors are valid as of early 2025 for hindustantimes.com
    articles = soup.find_all("div", class_="cartHolder")

    news_data = []
    
    for article in articles:
        # Headline
        title_tag = article.find("h3") or article.find("h2")
        if not title_tag:
            continue
            
        title = title_tag.get_text(strip=True)
        
        # Link
        link_tag = title_tag.find("a") or article.find("a")
        link = link_tag["href"] if link_tag and "href" in link_tag.attrs else ""
        
        # Make absolute URL if it's relative
        if link and not link.startswith("http"):
            link = "https://www.hindustantimes.com" + link
            
        news_data.append({
            "title": title,
            "url": link,
            "scraped_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        })
    
    return news_data


def save_to_csv(data, filename):
    """Save scraped data to CSV (append mode if file exists)"""
    if not data:
        print("No data to save.")
        return
    
    df = pd.DataFrame(data)
    
    # Append if file exists, otherwise create new file with header
    if os.path.exists(filename):
        df.to_csv(filename, mode="a", header=False, index=False)
        print(f"Appended {len(data)} rows to {filename}")
    else:
        df.to_csv(filename, index=False)
        print(f"Saved {len(data)} headlines to {filename}")


# ─── Main Execution ────────────────────────────────────────

def main():
    print(f"Scraping → {URL}")
    
    html = get_page_content(URL)
    if not html:
        return
    
    headlines = parse_headlines(html)
    
    if headlines:
        print(f"Found {len(headlines)} headlines")
        save_to_csv(headlines, OUTPUT_FILE)
    else:
        print("No headlines found. Selectors might be outdated.")


if __name__ == "__main__":
    main()
