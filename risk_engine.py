def calculate_risk(missing_headers, forms, cookies):

    score = 0

    # Header weights
    if "Content-Security-Policy" in missing_headers:
        score += 4

    if "Strict-Transport-Security" in missing_headers:
        score += 3

    if "X-Frame-Options" in missing_headers:
        score += 2

    if "X-Content-Type-Options" in missing_headers:
        score += 1

    # Forms
    if forms > 0:
        score += 1

    if forms > 10:
        score += 1

    # Cookies
    for cookie in cookies:

        if not cookie.get("secure", False):
            score += 2

    # Final rating
    if score >= 8:
        return "High"

    elif score >= 4:
        return "Medium"

    return "Low"