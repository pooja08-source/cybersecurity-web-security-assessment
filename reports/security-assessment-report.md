\# Security Assessment Report



\## 1. Introduction



This project focuses on assessing the security of a locally hosted OWASP Juice Shop web application. Basic security tests were performed to understand common web application security concepts and identify potential security weaknesses.



\## 2. Objective



To understand common web application vulnerabilities and perform basic security checks in an authorized testing environment.



\## 3. Testing Environment



\- Operating System: Windows 11

\- Application: OWASP Juice Shop

\- Target URL: http://localhost:3000

\- Browser: Google Chrome

\- Programming Language: Python 3.12

\- Testing Environment: Localhost



\## 4. Testing Activities



The following security checks were performed:



\- HTTP security header analysis

\- Invalid login authentication test

\- Input validation test

\- Access control test

\- Browser cookie inspection



\## 5. Findings



\### Practical 1: HTTP Security Header Analysis



\*\*Objective:\*\* To inspect the HTTP security headers configured in the local OWASP Juice Shop application.



\*\*Tool Used:\*\* Python 3.12



\*\*HTTP Status:\*\* 200 OK



\*\*Results:\*\*

\- X-Frame-Options: Present (SAMEORIGIN)

\- X-Content-Type-Options: Present (nosniff)

\- Content-Security-Policy: Not returned

\- Strict-Transport-Security: Not returned

\- Referrer-Policy: Not returned

\- Permissions-Policy: Not returned



\*\*Observation:\*\* Two of the six checked security headers were present in the HTTP response. Four were not returned.



\*\*Recommendation:\*\* Review the application security configuration and consider implementing suitable security headers based on the deployment environment. HSTS should be evaluated in an HTTPS deployment.



\*\*Evidence:\*\* evidence/http\_headers.txt



\### Practical 2: Invalid Login Authentication Test



\*\*Objective:\*\* To check how the application responds to invalid login credentials.



\*\*Test Performed:\*\* Entered a dummy email address and an incorrect password.



\*\*Result:\*\* The application rejected the login attempt and displayed "Invalid email or password".



\*\*Observation:\*\* The application did not allow login with the tested invalid credentials.



\*\*Recommendation:\*\* Use secure password handling and consider appropriate protections against repeated login attempts.



\### Practical 3: Input Validation Test



\*\*Objective:\*\* To observe how the application handles unusual user input.



\*\*Test Performed:\*\* Entered the harmless test string `' OR '1'='1` in the application search field.



\*\*Result:\*\* The application displayed "No results found" and did not crash.



\*\*Observation:\*\* No unexpected behavior was observed during this test. SQL injection was not confirmed or ruled out by this single test.



\*\*Recommendation:\*\* Apply proper input validation and parameterized database queries.



\### Practical 4: Access Control Test



\*\*Objective:\*\* To check whether an unauthenticated user can access a restricted application page.



\*\*Test Performed:\*\* Opened the administration page without logging in.



\*\*Target:\*\* http://localhost:3000/#/administration



\*\*Result:\*\* The application displayed a 403 access-denied message.



\*\*Observation:\*\* Access to the tested administration page was denied.



\*\*Recommendation:\*\* Maintain proper authentication and authorization checks for restricted resources.



\### Practical 5: Browser Cookie Inspection



\*\*Objective:\*\* To inspect cookies stored by the application in the browser.



\*\*Tool Used:\*\* Google Chrome Developer Tools.



\*\*Test Performed:\*\* Opened Application → Storage → Cookies → localhost.



\*\*Result:\*\* The following cookies were observed:



\- language = en

\- welcomebanner\_status = dismiss



\*\*Observation:\*\* Only two preference-related cookies were visible during the inspection. No authentication-related cookie was observed in this browser state. Therefore, authentication session-cookie security properties could not be evaluated.



\*\*Recommendation:\*\* Ensure that authentication cookies, when used, are configured with suitable HttpOnly, Secure and SameSite attributes.



\## 6. Overall Conclusion



The basic security assessment of the locally hosted OWASP Juice Shop application was completed successfully. Five practical checks were performed covering HTTP security headers, authentication, input validation, access control and browser cookie inspection.



The assessment provided practical knowledge of basic web application security testing. The observations and recommendations can help improve understanding of secure web application development and configuration.



\## 7. Limitations



\- Testing was restricted to the locally hosted OWASP Juice Shop application.

\- No public websites or third-party systems were tested.

\- Only basic security checks were performed.

\- The tests do not represent a complete penetration test.



