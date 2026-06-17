from urllib.parse import (
    urlparse,
    parse_qs
)


SENSITIVE_PARAMS = [

    "password",
    "token",
    "apikey",
    "api_key",
    "secret",
    "auth",
    "jwt",
    "session"

]


def extract_parameters(url):

    parsed = urlparse(url)

    params = parse_qs(
        parsed.query
    )

    parameter_names = list(
        params.keys()
    )

    sensitive = []

    for param in parameter_names:

        if param.lower() in SENSITIVE_PARAMS:

            sensitive.append(
                param
            )

    return {

        "parameters":
        parameter_names,

        "sensitive":
        sensitive

    }