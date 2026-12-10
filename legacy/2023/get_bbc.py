import requests
from bs4 import BeautifulSoup
import re

# Send a request to the sitemap URL
sitemap_url = "https://www.bbc.co.uk/food/sitemap.xml"
response = requests.get(sitemap_url)

if response.status_code == 200:
    # Parse the XML content using BeautifulSoup
    soup = BeautifulSoup(response.content, 'xml')

    # Find all URLs that match the regex
    regex_pattern = re.compile(r'https:\/\/www\.bbc\.co\.uk\/food\/recipes\/.+')
    matching_urls = [loc.text for loc in soup.find_all('loc') if regex_pattern.match(loc.text)]

    # Print the matching URLs
    for url in matching_urls:
        print(url)
else:
    print(f"Error: Unable to fetch sitemap. Status code: {response.status_code}")
