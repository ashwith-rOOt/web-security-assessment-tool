def detect_forms(soup):

    forms = soup.find_all("form")

    form_details = []

    login_detected = False
    password_detected = False
    csrf_found = False

    for form in forms:

        inputs = []

        for field in form.find_all(
            ["input", "textarea", "select"]
        ):

            field_type = field.get(
                "type",
                field.name
            ).lower()

            field_name = field.get(
                "name",
                ""
            )

            if field_type == "password":

                password_detected = True
                login_detected = True

            if any(
                token in field_name.lower()
                for token in [
                    "csrf",
                    "token",
                    "_token",
                    "authenticity_token"
                ]
            ):
                csrf_found = True

            inputs.append({

                "name": field_name,

                "type": field_type

            })

        form_details.append({

            "action":
            form.get(
                "action",
                "Not Specified"
            ),

            "method":
            form.get(
                "method",
                "GET"
            ).upper(),

            "inputs":
            inputs

        })

    return {

        "count":
        len(forms),

        "details":
        form_details,

        "login_detected":
        login_detected,

        "password_detected":
        password_detected,

        "csrf_found":
        csrf_found

    }