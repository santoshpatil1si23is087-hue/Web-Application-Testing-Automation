# Test Case Documentation

This document outlines the manual test scenarios that have been automated using Selenium in this project. It provides a clear overview of what is being tested and the expected outcomes.

## Module 1: Login Page (`index.html`)

### Test Case 1.1: Verify UI Elements Visibility
**Objective:** Ensure all critical elements are loaded and visible on the login page.
**Pre-conditions:** The user navigates to the Login page.
**Test Steps:**
1. Check if the Username input field is displayed.
2. Check if the Password input field is displayed.
3. Check if the "Sign In" button is displayed.
4. Check if the "Register here" link is displayed.
**Expected Result:** All UI elements should be visible to the user.

### Test Case 1.2: Verify Empty Form Validation (Negative)
**Objective:** Ensure the form cannot be submitted without filling in mandatory fields.
**Pre-conditions:** The user navigates to the Login page.
**Test Steps:**
1. Leave the username and password fields blank.
2. Click the "Sign In" button.
**Expected Result:** Error messages "Username is required" and "Password is required" should be displayed under their respective fields.

### Test Case 1.3: Verify Short Password Validation (Negative)
**Objective:** Ensure the system enforces password length requirements during login.
**Test Steps:**
1. Enter a valid username (e.g., `testuser`).
2. Enter a short password (e.g., `123`, less than 6 characters).
3. Click the "Sign In" button.
**Expected Result:** An error message "Password must be at least 6 characters" should be displayed.

### Test Case 1.4: Verify Invalid Credentials (Negative)
**Objective:** Ensure the system rejects incorrect username/password combinations.
**Test Steps:**
1. Enter `wronguser` in the username field.
2. Enter `wrongpassword` in the password field.
3. Click the "Sign In" button.
**Expected Result:** An error message indicating "Invalid credentials" should be displayed.

### Test Case 1.5: Verify Successful Login (Positive)
**Objective:** Ensure the user can log in with valid credentials.
**Test Steps:**
1. Enter `testuser` in the username field.
2. Enter `password123` in the password field.
3. Click the "Sign In" button.
**Expected Result:** A success message "Login successful! Welcome back, testuser." is displayed.

### Test Case 1.6: Verify Navigation to Registration Page
**Objective:** Ensure the link to the registration page works correctly.
**Test Steps:**
1. Click the "Register here" link at the bottom of the form.
**Expected Result:** The browser navigates to `register.html` and the page title contains "Register".

---

## Module 2: Registration Page (`register.html`)

### Test Case 2.1: Verify UI Elements Visibility
**Objective:** Ensure all critical elements are visible on the registration page.
**Test Steps:**
1. Check if Username, Email, Password, and Confirm Password fields are displayed.
2. Check if the Terms & Conditions checkbox is displayed.
3. Check if the "Register" button is displayed.
**Expected Result:** All UI elements should be visible.

### Test Case 2.2: Verify Empty Form Validation (Negative)
**Objective:** Ensure the form prevents submission when required fields and checkboxes are empty.
**Test Steps:**
1. Do not enter any data into the form.
2. Do not check the terms & conditions checkbox.
3. Click the "Register" button.
**Expected Result:** Proper validation messages for username, email, password, and the terms checkbox are displayed.

### Test Case 2.3: Verify Invalid Email Format (Negative)
**Objective:** Ensure the system validates email formats correctly.
**Test Steps:**
1. Enter a valid username.
2. Enter an invalid email address (e.g., `invalid-email`).
3. Click the "Register" button.
**Expected Result:** An error message "Please enter a valid email address" should be displayed.

### Test Case 2.4: Verify Password Mismatch (Negative)
**Objective:** Ensure the user is alerted if their password confirmation does not match.
**Test Steps:**
1. Fill all valid details.
2. Enter `password123` in the Password field.
3. Enter `password456` in the Confirm Password field.
4. Click the "Register" button.
**Expected Result:** An error message "Passwords do not match" should be displayed.

### Test Case 2.5: Verify Successful Registration (Positive)
**Objective:** Ensure user can successfully register when providing valid data and accepting terms.
**Test Steps:**
1. Enter a valid Username (`newuser123`).
2. Enter a valid Email (`newuser@example.com`).
3. Enter a valid Password (`StrongPass123`).
4. Enter the matching password in the Confirm Password field.
5. Check the terms and conditions checkbox.
6. Click the "Register" button.
**Expected Result:** A success message "Registration successful! You can now sign in." is displayed.
