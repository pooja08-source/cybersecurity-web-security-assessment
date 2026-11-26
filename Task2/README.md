# Web Application Security Testing

## Project Overview
This project performs basic web application security testing using the OWASP Juice Shop application hosted locally.

The objective is to identify potential security weaknesses, examine authentication and access controls, test input validation, and inspect HTTP security configurations.

## Application
- **Name:** OWASP Juice Shop
- **Target:** http://localhost:3000
- **Environment:** Windows 11

## Tools and Technologies
- Python 3.12
- Requests Library
- PowerShell
- Node.js
- OWASP Juice Shop
- Chrome Developer Tools
- Git and GitHub

## Testing Activities
1. HTTP methods and CORS inspection.
2. API response header analysis.
3. Unauthenticated user information check.
4. Basket access control testing.
5. Email validation testing.
6. Password strength validation testing.
7. Duplicate email registration testing.
8. User record access testing.
9. Security header inspection.
10. Invalid API endpoint error handling.
11. Server technology disclosure check.
12. Long search input handling.

## Potential Findings
- Insufficient backend email validation.
- Weak backend password validation.
- Wildcard CORS configuration requiring review.
- Additional security headers not observed.
- Unexpected HTTP 500 response for a non-existing API endpoint.

## Project Structure
```text
Task2/
├── README.md
├── reports/
│   ├── vulnerability_report.md
│   └── test_observations.md
├── evidence/
│   └── test_results.txt
└── tests/
    └── security_checks.py
```

## Execution

Install the required library:

```bash
py -m pip install requests
```

Run the security testing script:

```bash
py tests/security_checks.py
```

## Conclusion
The project successfully completed basic web application security checks on a locally hosted OWASP Juice Shop instance. Potential security weaknesses, positive access-control observations, and recommended improvements were documented.

All testing was performed within the local authorized testing environment.