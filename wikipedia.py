import requests
from bs4 import BeautifulSoup
import time
import wikipediaapi
# from integrate1 import topic

SERP_API_KEY = "82d4d1e************************67b2"  # Replace with your actual SerpAPI key
OUTPUT_FILE = "scraped_content.txt"


def get_wikipedia_url(query):
    """Finds a related Wikipedia URL for a given query."""
    wiki_wiki = wikipediaapi.Wikipedia(user_agent="DatasetGeneratorBot/1.0 (contact: your-email@example.com)", language="en")
    page = wiki_wiki.page(query)

    if page.exists():
        return page.fullurl
    else:
        return None


def get_accessible_search_results(query, num_results=50):
    """Fetches only accessible URLs from Google using SerpAPI."""
    url = "https://serpapi.com/search"
    params = {
        "engine": "google",
        "q": query,
        "api_key": SERP_API_KEY,
        "num": num_results
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()

        # Extract only accessible URLs
        urls = [
            result["link"] for result in data.get("organic_results", [])
            if "has_access" not in result or result["has_access"]
        ]

        print(f"✅ Found {len(urls)} accessible URLs for '{query}'")
        return urls
    except Exception as e:
        print(f"❌ Error fetching search results: {e}")
        return []

def scrape_website(url):
    """Scrapes text content from a given URL."""
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    }
    try:
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        paragraphs = soup.find_all("p")
        text = "\n".join([p.get_text() for p in paragraphs])

        return text[:3000]  # Limit to first 3000 characters to avoid overflow
    except Exception as e:
        return f"Error scraping {url}: {str(e)}"

def save_to_file(content, filename):
    """Appends scraped content to a text file."""
    with open(filename, "a", encoding="utf-8") as file:
        file.write(content + "\n")

def main1(query):
    # query = input("Enter a topic to search: ").strip()
    # query = topic
    # Ensure we have a Wikipedia URL
    wikipedia_url = get_wikipedia_url(query)

    # Get Google search results
    accessible_urls = get_accessible_search_results(query, num_results=50)
    
    if wikipedia_url and wikipedia_url not in accessible_urls:
        accessible_urls.insert(0, wikipedia_url)  # Ensure Wikipedia is always included

    if not accessible_urls:
        print("❌ No accessible URLs found. Exiting...")
        return

    print("\n🔄 Scraping content from URLs...\n")

    for url in accessible_urls:
        print(f"📄 Scraping: {url}")
        scraped_content = scrape_website(url)
        save_to_file(f"{scraped_content}", OUTPUT_FILE)
        time.sleep(2)  # Avoid hitting rate limits

    print(f"✅ Scraped data saved in '{OUTPUT_FILE}'")

