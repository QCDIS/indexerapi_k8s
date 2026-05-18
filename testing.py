import requests
import json
from pathlib import Path

def extract_urls_from_api(api_url, out_txt_path):
    # Fetch JSON from URL
    resp = requests.get(api_url)
    resp.raise_for_status()
    data = resp.json()

    urls = []
    # Loop through records in hits
    for hit in data.get("hits", {}).get("hits", []):
        # Collect from "links"
        links = hit.get("links", {}) or {}
        urls.extend([v for v in links.values() if v])

        # Collect from "metadata.files"
        for fmeta in hit.get("metadata", {}).get("files", []) or []:
            if "sourceUrl" in fmeta:
                urls.append(fmeta["sourceUrl"])

    # Write plain text, one URL per line
    Path(out_txt_path).write_text("\n".join(urls) + "\n", encoding="utf-8")

# Example usage:
# extract_urls_from_api(
#     "https://dar.elter-ri.eu/api/search/",
#     "eLTER_urls.txt"
# )



import requests
from urllib.parse import urlparse
from bs4 import BeautifulSoup
import json

def create_metadata(url, record_id):
    # Get domain
    parsed = urlparse(url)
    domain = parsed.netloc

    # Fetch page
    resp = requests.get(url)
    resp.raise_for_status()

    # Try to extract a <title>
    soup = BeautifulSoup(resp.text, "html.parser")
    page_title = soup.title.string.strip() if soup.title else "No title found"

    # Acronym fallback: use part of the path
    acronym = parsed.path.strip("/").split("/")[-1].upper()

    # Build JSON record
    record = {
        "id": record_id,
        "url": url,
        "domain": domain,
        "title": page_title,
        "acronym": acronym,
        "domain_names": [domain]
    }
    return record

urls = [
    "https://dar.elter-ri.eu/api/oar/online-assets?darAssetId=2p2f3-zv752&darAssetType=external-dataset",
    "https://dar.elter-ri.eu/api/external-datasets/2p2f3-zv752"
]

records = {}
for i, url in enumerate(urls, start=1):
    records[urlparse(url).netloc + urlparse(url).path] = create_metadata(url, i)

print(records)
# Save to file
# with open("metadata.json", "w", encoding="utf-8") as f:
#     json.dump(records, f, indent=2, ensure_ascii=False)

# print(json.dumps(records, indent=2))
