import json
def generate_report(results):

    html = """
    <html>
    <head>
        <title>Web Security Assessment Report</title>

        <style>

            body {
                font-family: Arial, sans-serif;
                margin: 20px;
                background-color: #f4f4f4;
            }

            h1 {
                text-align: center;
            }

            .card {
                background: white;
                border: 1px solid #ddd;
                border-radius: 8px;
                padding: 15px;
                margin-bottom: 15px;
            }

            .high {
                color: red;
                font-weight: bold;
            }

            .medium {
                color: orange;
                font-weight: bold;
            }

            .low {
                color: green;
                font-weight: bold;
            }

            .form-box {
                margin-left: 20px;
                padding: 10px;
                border-left: 3px solid #ccc;
                margin-bottom: 10px;
            }

        </style>

    </head>

    <body>

    <h1>Web Security Assessment Report</h1>
    """

    high_count = sum(
        1 for r in results
        if r.get("risk") == "High"
    )

    medium_count = sum(
        1 for r in results
        if r.get("risk") == "Medium"
    )

    low_count = sum(
        1 for r in results
        if r.get("risk") == "Low"
    )

    html += f"""
    <div class="card">

        <h2>Scan Summary</h2>

        <p><strong>Pages Scanned:</strong> {len(results)}</p>

        <p><strong>High Risk:</strong> {high_count}</p>

        <p><strong>Medium Risk:</strong> {medium_count}</p>

        <p><strong>Low Risk:</strong> {low_count}</p>

    </div>
    """

    for result in results:

        if "error" in result:
            continue

        risk_class = result["risk"].lower()

        form_html = ""

        for form in result.get("form_details", []):

            inputs_html = ""

            for inp in form.get("inputs", []):

                inputs_html += f"""
                <li>
                    {inp.get('name')} ({inp.get('type')})
                </li>
                """

            form_html += f"""
            <div class="form-box">

                <p>
                    <strong>Action:</strong>
                    {form.get('action')}
                </p>

                <p>
                    <strong>Method:</strong>
                    {form.get('method')}
                </p>

                <strong>Inputs:</strong>

                <ul>
                    {inputs_html}
                </ul>

            </div>
            """

        html += f"""
        <div class="card">

            <h2>{result["url"]}</h2>

            <p>
                <strong>Forms Found:</strong>
                {result["forms"]}
            </p>

            {form_html}

            <p>
                <strong>Parameters:</strong>
                {", ".join(result["parameters"]) if result["parameters"] else "None"}
            </p>

            <p>
                <strong>Missing Headers:</strong>
                {", ".join(result["missing_headers"]) if result["missing_headers"] else "None"}
            </p>

            <p>
                <strong>Cookies Found:</strong>
                {len(result["cookies"])}
            </p>

            <p>
                <strong>Risk Level:</strong>
                <span class="{risk_class}">
                    {result["risk"]}
                </span>
            </p>
            <p>
    <strong>Findings:</strong>
</p>

<ul>
{
''.join(
    f'<li>{finding}</li>'
    for finding in result.get(
        "findings",
        []
    )
)
}
</ul>

        </div>
        """

    html += """
    </body>
    </html>
    """

    with open(
        "reports/report.html",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(html)
    with open(
        "reports/report.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            results,
            file,
            indent=4
        )
    print("\n[+] Report Generated:")
    print("reports/report.html")
    print("reports/report.json")