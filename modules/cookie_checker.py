def check_cookies(cookies):

    findings = []

    for cookie in cookies:

        findings.append({

            "name": cookie.name,

            "secure": cookie.secure,

            "weak_cookie": not cookie.secure
        })

    return findings