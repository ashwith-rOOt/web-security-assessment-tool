import requests

from bs4 import BeautifulSoup

from urllib.parse import urlparse

from modules.form_detector import detect_forms
from modules.header_checker import check_headers
from modules.cookie_checker import check_cookies
from modules.parameter_extractor import extract_parameters
from modules.link_finder import find_links
from modules.finding_engine import generate_findings

from risk_engine import calculate_risk


def analyze_page(url):

    try:

        response = requests.get(
            url,
            timeout=5
        )

        if response.status_code != 200:

            return {

                "url": url,

                "error":
                f"HTTP {response.status_code}"

            }

        soup = BeautifulSoup(
            response.text,
            "html.parser"
        )

        base_domain = urlparse(
            url
        ).netloc

        links = find_links(
            soup,
            base_domain
        )

        forms = detect_forms(
            soup
        )

        missing_headers = check_headers(
            response.headers
        )

        cookies = check_cookies(
            response.cookies
        )

        parameters = extract_parameters(
            url
        )

        risk = calculate_risk(
            missing_headers,
            forms["count"],
            cookies
        )

        result = {

            "url": url,

            "forms":
            forms["count"],

            "form_details":
            forms["details"],

            "login_detected":
            forms["login_detected"],

            "password_detected":
            forms["password_detected"],

            "csrf_found":
            forms["csrf_found"],

            "parameters":
            parameters["parameters"],

            "sensitive_parameters":
            parameters["sensitive"],

            "missing_headers":
            missing_headers,

            "cookies":
            cookies,

            "internal_links":
            len(
                links["internal"]
            ),

            "external_links":
            len(
                links["external"]
            ),

            "risk":
            risk

        }

        result["findings"] = generate_findings(
            result
        )

        return result

    except Exception as e:

        return {

            "url": url,

            "error":
            str(e)

        }