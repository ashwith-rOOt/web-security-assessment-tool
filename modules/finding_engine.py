def generate_findings(result):

    findings = []

    for header in result["missing_headers"]:

        if header == "Content-Security-Policy":

            findings.append(
                "[HIGH] Missing Content Security Policy"
            )

        elif header == "Strict-Transport-Security":

            findings.append(
                "[HIGH] Missing Strict Transport Security"
            )

        elif header == "X-Frame-Options":

            findings.append(
                "[MEDIUM] Missing X-Frame-Options"
            )

        elif header == "X-Content-Type-Options":

            findings.append(
                "[LOW] Missing X-Content-Type-Options"
            )

    if result["login_detected"]:

        findings.append(
            "[INFO] Login Form Detected"
        )

    if result["password_detected"]:

        findings.append(
            "[INFO] Password Field Detected"
        )

    if result["login_detected"] and \
       not result["csrf_found"]:

        findings.append(
            "[MEDIUM] Possible Missing CSRF Protection"
        )

    for param in result[
        "sensitive_parameters"
    ]:

        findings.append(
            f"[MEDIUM] Sensitive Parameter: {param}"
        )

    for cookie in result["cookies"]:

        if cookie.get(
            "weak_cookie"
        ):

            findings.append(
                f"[LOW] Cookie '{cookie['name']}' Missing Secure Flag"
            )

    return findings