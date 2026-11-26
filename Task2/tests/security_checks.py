
import requests

BASE_URL = "http://localhost:3000"

def check_headers():
    print("\n--- HTTP SECURITY HEADERS ---")

    response = requests.get(BASE_URL, timeout=10)

    headers_to_check = [
        "Content-Security-Policy",
        "X-Frame-Options",
        "X-Content-Type-Options",
        "Strict-Transport-Security",
        "Referrer-Policy",
        "Permissions-Policy"
    ]

    for header in headers_to_check:
        if header in response.headers:
            print(f"[PRESENT] {header}: {response.headers[header]}")
        else:
            print(f"[MISSING] {header}")

def check_endpoint(path):
    print(f"\n--- API TEST: {path} ---")

    try:
        response = requests.get(
            BASE_URL + path,
            timeout=10
        )
        print("Status Code:", response.status_code)
    except requests.RequestException as error:
        print("Request Error:", error)

def main():
    print("OWASP JUICE SHOP - SECURITY CHECKS")

    check_headers()

    check_endpoint("/rest/user/whoami")
    check_endpoint("/rest/basket/1")
    check_endpoint("/api/Users/")

    print("\nSecurity checks completed.")

if __name__ == "__main__":
    main()
