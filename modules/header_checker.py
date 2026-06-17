SECURITY_HEADERS = [
    "Content-Security-Policy",
    "Strict-Transport-Security",
    "X-Frame-Options",
    "X-Content-Type-Options"
]


def check_headers(headers):

    missing = []

    for header in SECURITY_HEADERS:

        if header not in headers:
            missing.append(header)

    return missing