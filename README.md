📰 Task 3 – Web Scraper for News Headlines
🎯 Objective

Automate the collection of top news headlines from a public website using Python.
This task demonstrates skills in web scraping, HTTP requests, and HTML parsing using requests and BeautifulSoup.

🧰 Tools & Libraries

Python 3.x

Requests → for sending HTTP GET requests

BeautifulSoup (bs4) → for parsing and extracting HTML content

Install them using:

pip install requests beautifulsoup4

🧠 Key Concepts

HTTP GET Request – Fetches web page content

User-Agent Header – Mimics a real browser to prevent blocking

HTML Parsing – Extracts <h2> or <title> tags for headlines

File Handling – Saves the extracted headlines to a .txt file

💻 Script: task3_news_scraper.py

This script:

Sends a request to the BBC News homepage

Parses the HTML to find all <h2> tags (which usually contain headlines)

Saves the extracted titles in a headlines.txt file

⚙️ How to Run

Clone or download this repository.

Open a terminal in the project folder.

Run the script:

python task3_news_scraper.py


Check the generated file:

headlines.txt


It will contain a numbered list of current news headlines.

📁 Example Output (headlines.txt)
1. Israel and Hamas resume ceasefire talks in Qatar
2. Global markets steady after week of volatility
3. NASA confirms water traces on Mars
4. AI technology reshaping global industries
