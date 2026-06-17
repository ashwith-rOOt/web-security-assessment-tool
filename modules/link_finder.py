from urllib.parse import urlparse


def find_links(soup, base_domain):

    internal_links = []
    external_links = []

    for tag in soup.find_all("a"):

        href = tag.get("href")

        if not href:
            continue

        if href.startswith("http"):

            domain = urlparse(href).netloc

            if domain == base_domain:
                internal_links.append(href)

            else:
                external_links.append(href)

    return {
        "internal": list(set(internal_links)),
        "external": list(set(external_links))
    }