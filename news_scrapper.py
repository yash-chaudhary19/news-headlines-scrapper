# task3_news_scraper.py
import requests
from bs4 import BeautifulSoup

# Choose a public news website (example: BBC)
URL = "https://www.bbc.com/news"

# Set up headers to mimic a browser
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/124.0.0.0 Safari/537.36"
}

try:
    # Step 1: Fetch the HTML content
    response = requests.get(URL, headers=headers)
    response.raise_for_status()  # Raise an error for bad status

    # Step 2: Parse the HTML using BeautifulSoup
    soup = BeautifulSoup(response.text, "html.parser")

    # Step 3: Extract all headline tags (h2 tags are common for news)
    headlines = []
    for h2_tag in soup.find_all("h2"):
        title = h2_tag.get_text(strip=True)
        if title and len(title.split()) > 2:  # Filter out short/irrelevant text
            headlines.append(title)

    # Step 4: Save the headlines to a text file
    with open("headlines.txt", "w", encoding="utf-8") as file:
        for i, headline in enumerate(headlines, start=1):
            file.write(f"{i}. {headline}\n")

    print(f"✅ Successfully saved {len(headlines)} headlines to 'headlines.txt'.")

except requests.exceptions.RequestException as e:
    print(f"❌ Error fetching the webpage: {e}")
except Exception as e:
    print(f"⚠️ An unexpected error occurred: {e}")
