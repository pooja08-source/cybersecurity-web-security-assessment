\# Cybersecurity Web Application Security Assessment



\## Project Overview

This project was completed as part of the YR NOVATECH Cyber Security Virtual Internship.



The project focuses on performing basic security assessments on a locally hosted OWASP Juice Shop web application.



\## Objective

To understand basic web application security concepts and perform practical security checks in an authorized testing environment.



\## Testing Environment

\- Operating System: Windows 11

\- Application: OWASP Juice Shop

\- Target URL: http://localhost:3000

\- Browser: Google Chrome

\- Programming Language: Python 3.12



\## Tools Used

\- OWASP Juice Shop

\- Python

\- Google Chrome Developer Tools

\- PowerShell



\## Security Tests Performed

1\. HTTP Security Header Analysis

2\. Authentication Security Testing

3\. Input Validation Testing

4\. Access Control Testing

5\. Session and Cookie Security Inspection



\## Project Structure



```text

internCA/

├── README.md

├── scope.md

├── reports/

│   ├── security-assessment-report.md

│   └── identified-risks.md

├── scripts/

│   └── security\_checks.py

└── evidence/

&#x20;   └── http\_headers.txt

```



\## Key Observations

\- Two of the six checked HTTP security headers were present.

\- Invalid login credentials were rejected.

\- The search input test did not produce a visible error or crash.

\- Unauthenticated access to the tested administration page was denied.

\- Two preference-related cookies were observed.



\## Limitations

\- Testing was restricted to a local OWASP Juice Shop instance.

\- Only basic security checks were performed.

\- The assessment does not represent a complete penetration test.



\## Conclusion

This project provided practical experience in basic web application security assessment, authentication testing, input validation, access control and cookie inspection.



All testing was performed in a controlled local environment.



