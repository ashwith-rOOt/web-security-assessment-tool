import requests

from bs4 import BeautifulSoup

from urllib.parse import urljoin, urlparse


visited = set()


def crawl(url, depth=2):

    urls = []

    if depth <= 0:
        return urls

    if url in visited:
        return urls

    visited.add(url)

    urls.append(url)

    try:

        response = requests.get(url, timeout=5)

        soup = BeautifulSoup(response.text, "html.parser")

        base_domain = urlparse(url).netloc

        for link in soup.find_all("a"):

            href = link.get("href")

            if not href:
                continue

            full_url = urljoin(url, href)

            parsed = urlparse(full_url)

            # Stay inside same domain
            if parsed.netloc != base_domain:
                continue

            # Ignore anchors
            if "#" in full_url:
                continue

            # Ignore mail links
            if full_url.startswith("mailto:"):
                continue

            # Ignore javascript links
            if full_url.startswith("javascript:"):
                continue

            urls.extend(
                crawl(
                    full_url,
                    depth - 1
                )
            )

    except Exception:
        pass

    return urls