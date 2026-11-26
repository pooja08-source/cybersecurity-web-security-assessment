
import urllib.request
from urllib.error import URLError, HTTPError
from datetime import datetime

TARGET = "http://localhost:3000"

security_headers = [
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Strict-Transport-Security",
    "Referrer-Policy",
    "Permissions-Policy"
]

print("OWASP JUICE SHOP - HTTP SECURITY HEADER CHECK")
print("=" * 50)
print("Target:", TARGET)

try:
    request = urllib.request.Request(
        TARGET,
        headers={"User-Agent": "LocalSecurityAssessment/1.0"}
    )

    with urllib.request.urlopen(request, timeout=10) as response:
        headers = response.headers

        print("HTTP Status:", response.status)
        print("\nSECURITY HEADER RESULTS")
        print("-" * 50)

        results = []

        for header in security_headers:
            value = headers.get(header)

            if value:
                result = f"[PRESENT] {header}: {value}"
            else:
                result = f"[MISSING] {header}: Not returned"

            print(result)
            results.append(result)

        report = [
            "HTTP SECURITY HEADER ASSESSMENT",
            "Target: " + TARGET,
            "Date: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "HTTP Status: " + str(response.status),
            "",
            *results
        ]

        with open("evidence/http_headers.txt", "w") as file:
            file.write("\n".join(report))

        print("\nEvidence saved to evidence/http_headers.txt")

except (URLError, HTTPError, TimeoutError) as error:
    print("Connection failed:", error)
    print("Check whether Juice Shop is running.")
