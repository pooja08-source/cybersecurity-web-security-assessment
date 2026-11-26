# Task 2 – Security Testing Observations

**Application:** OWASP Juice Shop  
**Target:** http://localhost:3000  
**Environment:** Local Windows 11

## Test 1: HTTP Methods and CORS

**Command:** `Invoke-WebRequest http://localhost:3000 -Method Options -UseBasicParsing`

**Output:**
- Status: 204
- Allowed methods: GET, HEAD, PUT, PATCH, POST, DELETE
- Access-Control-Allow-Origin: *

**Result:** Multiple HTTP methods and wildcard CORS origin were observed. Further review is required.

## Test 2: API CORS and Response Headers

**Endpoint:** `/rest/products/search?q=test`

**Output:**
- Status: 200 OK
- Access-Control-Allow-Origin: *
- X-Content-Type-Options: nosniff
- X-Frame-Options: SAMEORIGIN

**Result:** Product search API responded successfully.

## Test 3: Unauthenticated User Information

**Endpoint:** `/rest/user/whoami`

**Output:** `{"user":{}}`

**Status:** 200 OK

**Result:** An empty user object was returned. No sensitive information was observed.

## Test 4: Unauthenticated Basket Access

**Endpoint:** `/rest/basket/1`

**Output:** 401 Unauthorized

**Result:** Unauthenticated basket access was blocked.

## Test 5: Invalid Email Registration

**Test Input:** `invalid-email`

**Endpoint:** `/api/Users/`

**Output:** 201 Created

**Result:** An invalid-format email was accepted by the API.

## Test 6: User Record Access

**Endpoint:** `/api/Users/26`

**Output:** 401 Unauthorized

**Result:** Unauthenticated user record access was blocked.

## Test 7: Weak Password Registration

**Test Input:** `123`

**Endpoint:** `/api/Users/`

**Output:** 201 Created

**Result:** The API accepted a three-character password.

## Test 8: Duplicate Email Registration

**Test Input:** `shortpass_test@example.com` (already registered)

**Output:** 400 Bad Request

**Result:** Duplicate registration was rejected.

## Test 9: Frontend Password Validation

**Test Input:** `123`

**Output:** Password must be 5-40 characters long.

**Additional Check:** `TestPass123!` was accepted by the frontend validation.

**Result:** Frontend validation was present, but backend validation was inconsistent.

## Test 10: Frontend Email Validation

**Test Input:** `invalid-email`

**Output:** Email address is not valid.

**Result:** Frontend rejected the invalid email. Registration was not submitted.

## Test 11: Basket ID 2 Access

**Endpoint:** `/rest/basket/2`

**Output:** 401 Unauthorized

**Result:** Unauthenticated access was blocked.

## Test 12: User List Access

**Endpoint:** `/api/Users/`

**Output:** 401 Unauthorized

**Result:** Unauthenticated access to the user list was blocked.

## Test 13: API Security Headers

**Endpoint:** `/rest/products/search?q=test`

**Observed Headers:**
- Access-Control-Allow-Origin: *
- X-Content-Type-Options: nosniff
- X-Frame-Options: SAMEORIGIN
- Feature-Policy: payment 'self'

**Not Observed:** Content-Security-Policy, Strict-Transport-Security, Referrer-Policy and Permissions-Policy.

**Result:** Some security headers were present; additional headers require review.

## Test 14: Invalid API Endpoint

**Endpoint:** `/api/test-not-found`

**Output:** 500 Internal Server Error

**Error Details:** No message returned by PowerShell.

**Result:** Unexpected error response observed for a non-existing endpoint.

## Test 15: Server Technology Disclosure

**Endpoint:** `/`

**Observed:** Server and X-Powered-By headers were not present.

**Result:** No technology disclosure through these headers was observed.

## Test 16: Long Search Input

**Test Input:** 500 characters

**Endpoint:** `/rest/products/search`

**Output:**
- Status: 200 OK
- Response: `{"status":"success","data":[]}`

**Result:** The application handled the tested long input without an observed crash.

## Overall Result

A total of 16 basic security checks were performed. Potential weaknesses and positive security observations were recorded for further review.