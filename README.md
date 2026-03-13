# Web Application Testing Automation using Selenium

A beginner-friendly and professional project demonstrating automated testing of a web application using Selenium WebDriver and Pytest. This project is ideal for understanding core automation concepts and serves as a solid foundation for QA automation internship interviews.

## Project Overview

This project includes two main components:
1. **The Web Application (`webapp/`)**: A simple, clean, and minimal HTML/CSS/JS frontend with a Login and Registration page. It features client-side form validation mechanisms for demonstrating UI interactions.
2. **The Automation Framework (`tests/`)**: A Python-based testing framework using Pytest and Selenium WebDriver to automate UI tests and validate the web application's functionality.

### Key Features Demonstrated
- **Automated Login & Registration Testing**: End-to-end testing of user flows.
- **Form Validation Testing**: Verifying mandatory fields, email formats, and password lengths.
- **Positive and Negative Test Scenarios**: Ensuring the app behaves correctly for valid inputs and handles invalid inputs gracefully.
- **UI Consistency Checks**: Validating that all necessary UI elements are visible.
- **Failure Screenshots**: Automatically capturing screenshots when an automated test fails.
- **HTML Test Reports**: Generating professional HTML reports using `pytest-html`.

## Folder Structure
```
SELENIUM/
├── webapp/                 # The target web application to be tested
│   ├── index.html          # Login Page
│   ├── register.html       # Registration Page
│   ├── style.css           # UI Styling
│   └── script.js           # Client-side form validation logic
├── tests/                  # Selenium Test automation framework
│   ├── conftest.py         # Pytest fixtures and WebDriver setup/teardown
│   ├── test_login.py       # Test suite for Login Page
│   └── test_register.py    # Test suite for Registration Page
├── screenshots/            # Directory where failure screenshots are saved (auto-created)
├── requirements.txt        # Python dependencies
├── test_cases.md           # Documentation of manual test cases
└── README.md               # This file
```

## Setup Instructions

### Prerequisites
- Python 3.7+ installed.
- Google Chrome browser installed.

### Step-by-Step Installation

1. **Open a terminal/command prompt** in the project root directory (`SELENIUM/`).
2. **(Optional) Create a virtual environment** to keep dependencies isolated:
   ```bash
   python -m venv venv
   # On Windows: venv\Scripts\activate
   # On Mac/Linux: source venv/bin/activate
   ```
3. **Install the required dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   *This installs Selenium, Pytest, Pytest-HTML, and WebDriver-Manager.*

## Running the Project

This section details how to verify the project manually as a user, and how to execute the automated test framework.

### Phase 1: Manual Verification (The Web App)
Before automating, you should understand how the application handles validation.
1. Open your File Explorer and navigate to `SELENIUM/webapp`.
2. Double-click on `index.html` to open it in your browser.
3. **What to verify:**
   - Click "Sign In" with empty fields to see the custom JavaScript validation errors ("Username is required", etc.).
   - Type short passwords (e.g. `123`) to see length validations.
   - Enter `testuser` and `password123` to see the "Login successful!" message.
   - Click "Register here" to view the registration form and test email format validation and password mismatch rules.

### Phase 2: Automated Test Execution
This framework uses `pytest` and `selenium` to automatically open Google Chrome and perform the manual tests detailed above, but at machine speed!

**1. Run all tests and generate a report:**
```bash
pytest --html=report.html -v
```
*The `-v` flag shows detailed output for each test.*

**What to verify during execution:**
- You will see Google Chrome physically open and navigate to the local HTML files.
- You will see Selenium rapidly typing into inputs and clicking buttons.
- In your terminal, you will see `PASSED` next to each test scenario (e.g., `test_successful_registration PASSED`).

**2. Review the HTML Test Report:**
After the tests finish, open the newly generated `report.html` file in your browser to view a professional QA test execution report containing the success rate and details of every test run.

**3. Automatic Failure Screenshots (Advanced Architecture):**
The framework is designed with a Pytest hook (`pytest_runtest_makereport` inside `tests/conftest.py`). 
If any test fails, Selenium will automatically take a screenshot of the browser at that exact moment and save it to the `screenshots/` directory. It also embeds this image into the `report.html` file to make debugging easy for developers!

---

## Technical Details: How It Works

### The Architecture
- **Conftest (`tests/conftest.py`)**: This is the heart of the Pytest framework. It uses a `setup` fixture to automatically download the correct ChromeDriver using `webdriver-manager`, launches Chrome, maximizes the window, and injects the Webdriver instance into the test classes. It handles setup and teardown automatically.
- **Test Modules (`tests/test_...`)**: Tests are grouped logically into classes (`TestLogin`, `TestRegister`). They use Selenium's `WebDriverWait` (Explicit Waits) to wait for error messages or success banners to appear on the screen, verifying that the UI reacts fast enough and correctly.

### Overcoming Technical Challenges
During development, we encountered a challenge where clicking the "Register" button via Selenium with an invalid email triggered Google Chrome's native HTML5 validation popup. This built-in browser behavior blocked the `onsubmit` event, preventing our custom JavaScript rules from running.
To solve this and ensure our automated tests could reliably verify our *custom* validation logic, we added the `novalidate` attribute to the HTML `<form>` tag. This allows our JavaScript to fully control the user experience and validation process!
