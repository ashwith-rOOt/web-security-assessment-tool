from crawler import crawl

from analyzer import analyze_page

from report_generator import generate_report


def main():

    target = input(
        "Enter Target URL: "
    ).strip()

    if not target:

        print(
            "Please enter a valid URL."
        )

        return

    print(
        "\nStarting Scan...\n"
    )

    urls = crawl(
        target,
        depth=2
    )

    urls = list(
        set(urls)
    )

    print(
        "Pages Found:",
        len(urls)
    )

    results = []

    for url in urls:

        print(
            "Analyzing:",
            url
        )

        result = analyze_page(
            url
        )
        print(result)
        if "error" in result:

            print(
                f"[!] Failed: {url} -> {result['error']}"
            )

            continue

        results.append(
            result
        )

    if len(results) == 0:

        print(
            "\nNo valid pages were analyzed."
        )

        return

    generate_report(
        results
    )


if __name__ == "__main__":

    main()