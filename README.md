# Web Security Assessment Tool

A Python-based Web Security Assessment Tool designed to perform basic security analysis of web applications. This project was built as part of my cybersecurity learning journey to gain hands-on experience in web application security, HTTP communication, and security assessment automation.

## Overview

The Web Security Assessment Tool scans a target website and performs multiple security checks to identify common security weaknesses. It helps analyze forms, HTTP security headers, cookie configurations, and generates a basic security assessment report.

The goal of this project is to understand how security assessment tools work internally while developing practical skills in web security testing and automation.

---

## Features

### Website Crawling

* Connects to target websites
* Retrieves page content for analysis
* Extracts relevant information required for security checks

### Form Detection

* Detects HTML forms present on a webpage
* Identifies potential user input points
* Helps understand the application's attack surface

### Security Header Analysis

Checks for important security headers including:

* Content-Security-Policy (CSP)
* Strict-Transport-Security (HSTS)
* X-Frame-Options
* X-Content-Type-Options
* Referrer-Policy

### Cookie Security Checks

Analyzes cookies for:

* Secure Flag
* HttpOnly Flag
* SameSite Attribute

### Basic Risk Reporting

* Highlights missing security controls
* Provides simple risk observations
* Generates an easy-to-read assessment summary

---

## Technologies Used

* Python
* Requests
* BeautifulSoup4
* HTML
* HTTP Protocol

---

## Project Structure

```text
Web-Security-Assessment-Tool/
│
├── main.py
├── crawler.py
├── analyzer.py
├── risk_engine.py
├── report_generator.py
│
├── modules/
│   ├── form_detector.py
│   ├── parameter_extractor.py
│   ├── header_checker.py
│   └── cookie_checker.py
│
├── reports/
│   └── report.html
│
├── requirements.txt
└── README.md
```

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Web-Security-Assessment-Tool.git
```

Move into the project directory:

```bash
cd Web-Security-Assessment-Tool
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the tool:

```bash
python main.py
```

Enter the target website URL when prompted.

Example:

```text
Enter Target URL:
https://example.com
```

The tool will perform the assessment and display the findings.

---

## Sample Checks Performed

✔ Website Reachability

✔ Form Detection

✔ Security Header Verification

✔ Cookie Security Analysis

✔ Basic Risk Assessment

---

## Learning Outcomes

This project helped me understand:

* HTTP Requests and Responses
* Web Application Architecture
* Security Headers
* Cookie Security Mechanisms
* Web Security Assessment Methodologies
* Python-Based Security Automation
* Modular Software Development

---

## Future Roadmap

### Version 2

* Parameter Extraction
* Improved Risk Scoring Engine
* Enhanced Reporting
* Better Finding Classification

### Version 3

* Advanced Web Security Checks
* Authentication Analysis
* Expanded Vulnerability Detection
* Improved User Interface
* Exportable Security Reports

---

## Disclaimer

This tool is developed strictly for educational and authorized security assessment purposes. Users should only scan systems and websites they own or have explicit permission to test.

---

## Author

**V. Ashwith**

Cybersecurity Student | Security Tool Development Enthusiast

Focused on Web Security, Application Security, and Cybersecurity Automation Projects.
