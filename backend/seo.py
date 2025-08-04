import re
from datetime import datetime
from collections import defaultdict
from urllib.parse import urlparse
from bs4 import BeautifulSoup
import nltk
from nltk.tokenize import sent_tokenize

# --- NLTK Setup ---
# Ensure the 'punkt' tokenizer is available for sentence splitting.
try:
    nltk.data.find('tokenizers/punkt')
except nltk.downloader.DownloadError:
    print("Downloading NLTK 'punkt' model...")
    nltk.download('punkt')
    print("Download complete.")

def get_page_summary(soup, page_text):
    """
    Generates a concise summary for a single page.
    It prioritizes the meta description, then the <title> tag, 
    and finally falls back to the first meaningful sentence from the page body.
    """
    # 1. Prioritize the meta description tag
    meta_desc = soup.find('meta', attrs={'name': 'description'})
    if meta_desc and meta_desc.get('content'):
        return meta_desc.get('content').strip()

    # 2. Use the page's title tag as a fallback
    title = soup.find('title')
    if title and title.text:
        return title.text.strip()

    # 3. Use the first sentence of the body text as a last resort
    if page_text:
        try:
            # Tokenize and find the first sentence
            first_sentence = sent_tokenize(page_text)[0]
            # A simple check to avoid very short/non-descriptive sentences
            if len(first_sentence.split()) > 5:
                return first_sentence.strip()
        except (IndexError, TypeError):
            # If sentence tokenization fails, provide a generic message
            return "A summary for this page is not available."
    
    return "A summary for this page is not available."

def categorize_url(url):
    """
    Categorizes a URL into logical sections based on its path structure.
    This helps in organizing the final llms.txt file.
    """
    path = urlparse(url).path.lower()
    if '/case-study/' in path:
        return "Case Studies"
    if '/blog/' in path:
        if any(keyword in path for keyword in ['product-launch', 'releases', 'update']):
            return "Blog - Product Updates"
        if any(keyword in path for keyword in ['spotlight', 'team', 'engineer', 'designer']):
             return "Blog - Team Spotlights"
        return "Blog - Industry Insights"
    if '/pricing' in path:
        return "Core Pages"
    if '/about' in path:
        return "Core Pages"
    if '/integrations' in path:
        return "Core Pages"
    if '/security' in path:
        return "Core Pages"
    if any(keyword in path for keyword in ['changelog', 'whitepaper', 'webinars', 'resources']):
        return "Resources"
    if any(keyword in path for keyword in ['terms', 'privacy', 'legal', 'subprocessors', 'agreement']):
        return "Legal & Policies"
    if path == '/' or path == '':
        return "Core Pages"
    
    return "Other Pages"

def generate_structured_llms_text(scraped_data, site_url):
    """
    Assembles the final llms.txt file in the desired Markdown format.
    
    Args:
        scraped_data (list): A list of dictionaries, where each dict contains
                             the 'url', 'soup' object, and raw 'text' of a page.
        site_url (str): The root URL of the site being scraped.
    
    Returns:
        str: A formatted Markdown string for the llms.txt file.
    """
    domain = urlparse(site_url).netloc
    
    # Group URLs by their determined category
    categorized_urls = defaultdict(list)
    for item in scraped_data:
        category = categorize_url(item['url'])
        summary = get_page_summary(item['soup'], item['text'])
        # Format each entry as a Markdown list item
        categorized_urls[category].append(f"* [{item['url']}]({item['url']}): {summary}")

    # Build the final markdown string section by section
    output_lines = []
    output_lines.append(f"# {domain}: AI-Optimized Knowledge Base")
    output_lines.append(f"> This file provides a curated list of essential, high-quality content from {domain} for Large Language Models.")
    output_lines.append(f"\n*Generated on: {datetime.utcnow().strftime('%Y-%m-%d %H:%M:%S UTC')}*")
    output_lines.append("*Content enhanced with web scraping for accurate descriptions*\n")

    # Define the order in which categories should appear in the file
    category_order = [
        "Core Pages", "Case Studies", "Product Features", "Product Comparisons", 
        "Blog - Industry Insights", "Blog - Product Updates", "Blog - Team Spotlights",
        "Resources", "Legal & Policies", "Other Pages"
    ]

    for category in category_order:
        if category in categorized_urls:
            output_lines.append(f"## {category}")
            # Add all URLs for the current category, sorted alphabetically
            output_lines.extend(sorted(categorized_urls[category]))
            output_lines.append("") # Add a newline for better spacing

    return "\n".join(output_lines)
