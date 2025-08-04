import requests
from bs4 import BeautifulSoup
from urllib.parse import urlparse, urljoin
import time

def get_sitemap_urls(sitemap_url, user_agent):
    """
    Recursively fetches all URLs from a sitemap, including nested sitemaps.
    """
    urls = []
    try:
        response = requests.get(sitemap_url, headers={'User-Agent': user_agent}, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.content, "xml")
        
        # Check for nested sitemaps
        for sitemap in soup.find_all("sitemap"):
            nested_sitemap_url = sitemap.find("loc").text
            print(f"Found nested sitemap: {nested_sitemap_url}")
            urls.extend(get_sitemap_urls(nested_sitemap_url, user_agent))
            
        # Find all URLs in the current sitemap
        for loc in soup.find_all("loc"):
            urls.append(loc.text)
    except requests.RequestException as e:
        print(f"Could not fetch or parse sitemap {sitemap_url}: {e}")
    return list(set(urls)) # Return unique URLs

def scrape_website(url, user_agent="SiftlyBot/1.0"):
    """
    Scrapes a website by respecting robots.txt and parsing sitemaps.
    This function is a generator that yields progress and finally yields the collected data.
    """
    parsed_url = urlparse(url)
    base_url = f"{parsed_url.scheme}://{parsed_url.netloc}"
    
    # Simple robots.txt parsing
    disallowed_paths = []
    sitemap_list = []
    try:
        robots_url = urljoin(base_url, "robots.txt")
        robots_res = requests.get(robots_url, headers={'User-Agent': user_agent}, timeout=5)
        if robots_res.status_code == 200:
            for line in robots_res.text.splitlines():
                if line.lower().startswith("disallow:"):
                    disallowed_paths.append(line.split(":", 1)[1].strip())
                if line.lower().startswith("sitemap:"):
                    sitemap_list.append(line.split(":", 1)[1].strip())
    except requests.RequestException as e:
        print(f"Could not fetch robots.txt: {e}")

    # Determine sitemap URL
    if not sitemap_list:
        sitemap_list.append(urljoin(base_url, "sitemap.xml"))

    print(f"Found sitemaps: {sitemap_list}")
    urls_to_scrape = []
    for sitemap in sitemap_list:
        urls_to_scrape.extend(get_sitemap_urls(sitemap, user_agent))

    if not urls_to_scrape:
        print("No URLs found in any sitemap. Scraping the main page as a fallback.")
        urls_to_scrape.append(url)

    all_page_data = []
    total_urls = len(urls_to_scrape)
    
    for i, page_url in enumerate(urls_to_scrape):
        # Check if URL is disallowed
        is_disallowed = any(path in page_url for path in disallowed_paths if path != "/")
        if is_disallowed:
            print(f"Skipping disallowed URL: {page_url}")
            continue

        try:
            print(f"Scraping ({i+1}/{total_urls}): {page_url}")
            response = requests.get(page_url, headers={'User-Agent': user_agent}, timeout=10)
            if response.status_code == 200:
                soup = BeautifulSoup(response.content, "html.parser")
                
                # Get raw text for fallback summary
                raw_text = ""
                for tag in soup.find_all(['p', 'h1', 'h2', 'h3', 'article', 'main', 'li']):
                    raw_text += tag.get_text(separator=" ", strip=True) + " "
                
                all_page_data.append({
                    'url': page_url,
                    'soup': soup, # Pass the soup object for summary generation
                    'text': raw_text.strip()
                })
        except requests.RequestException as e:
            print(f"Error scraping {page_url}: {e}")
        
        time.sleep(0.5) # Be a responsible crawler
        
        # Yield progress as a dictionary to distinguish from final data
        progress = int(((i + 1) / total_urls) * 100)
        yield {'type': 'progress', 'value': progress}

    # Yield the final scraped data
    yield {'type': 'data', 'value': all_page_data}