\## Practical 2: Authentication Security Testing



\*\*Test:\*\* Login using invalid credentials.



\*\*Test Email:\*\* invaliduser123@example.com



\*\*Test Password:\*\* WrongPassword123!



\*\*Login Result:\*\* Login unsuccessful.



\*\*Error Message:\*\* Invalid email or password.



\*\*Observation:\*\* The application rejected the invalid credentials and displayed an error message. The user was not logged in.



\*\*Security Assessment:\*\* Basic invalid-login handling worked as expected. Further testing is required to assess password policies, rate limiting and account lockout protections.





\## Practical 3: Input Validation Testing



\*\*Test:\*\* Special-character input in the search field.



\*\*Test Input:\*\* ' OR '1'='1



\*\*Result:\*\* No results found.



\*\*Observation:\*\* The application displayed a normal search message and continued working without a visible error or crash.



\*\*Security Assessment:\*\* No SQL injection vulnerability was confirmed by this test. Further testing is required to evaluate input handling and backend query safety.



\*\*Status:\*\* Initial input validation check completed.





\## Practical 4: Access Control Testing



\*\*Test:\*\* Accessing the administration page without authentication.



\*\*Target URL:\*\* http://localhost:3000/#/administration



\*\*HTTP Response:\*\* 403 Forbidden



\*\*Displayed Message:\*\* You are not allowed to access this page!



\*\*Observation:\*\* The application denied access to the administration page for an unauthenticated user.



\*\*Security Assessment:\*\* Access restriction worked as expected for this tested page. Further testing is required to assess authorization across other protected resources.



\*\*Status:\*\* Initial access-control check completed.





\## Practical 5: Session and Cookie Security Inspection



\*\*Test:\*\* Inspect browser cookies using Chrome Developer Tools.



\*\*Target:\*\* http://localhost:3000



\*\*Cookies Identified:\*\*

1\. language – en

2\. welcomebanner\_status – dismiss



\*\*Observation:\*\* Two cookies were visible in browser storage. The security attributes were not verified as enabled during the inspection.



\*\*Security Assessment:\*\* Further investigation is required to determine whether authentication-related cookies have appropriate security attributes. The two observed cookies appear to store application preferences.



\*\*Status:\*\* Basic cookie inspection completed.



\*\*Additional Observation:\*\* No other cookies were visible during the browser inspection. The two identified cookies were related to language and welcome banner preferences. No authentication-related cookie was observed.



\*\*Conclusion:\*\* Basic browser cookie inspection was completed. Authentication session-cookie security could not be evaluated because no authentication cookie was observed.

