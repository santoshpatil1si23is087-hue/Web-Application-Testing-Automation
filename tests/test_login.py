import os
import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.mark.usefixtures("setup")
class TestLogin:
    """Test suite for the Login Page"""

    def setup_method(self):
        """Navigate to the login page before each test"""
        # Get absolute path to the local HTML file
        curr_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(curr_dir, '..', 'webapp', 'index.html')
        self.driver.get(f"file:///{file_path}")
        
        # Maximize window
        self.driver.maximize_window()
        # Wait for page load
        time.sleep(1)

    def test_ui_elements_visibility(self):
        """Test if all necessary UI elements on the login page are visible"""
        assert self.driver.find_element(By.ID, "username").is_displayed(), "Username field missing"
        assert self.driver.find_element(By.ID, "password").is_displayed(), "Password field missing"
        assert self.driver.find_element(By.ID, "loginBtn").is_displayed(), "Login button missing"
        assert self.driver.find_element(By.ID, "registerLink").is_displayed(), "Register link missing"

    def test_empty_credentials_validation(self):
        """Negative Test: Verify validation messages when submitting empty form"""
        login_btn = self.driver.find_element(By.ID, "loginBtn")
        login_btn.click()
        
        # Wait for error message to appear
        username_error = WebDriverWait(self.driver, 5).until(
            EC.visibility_of_element_located((By.ID, "usernameError"))
        )
        password_error = self.driver.find_element(By.ID, "passwordError")
        
        assert "Username is required" in username_error.text
        assert "Password is required" in password_error.text

    def test_short_password_validation(self):
        """Negative Test: Verify validation message for short password"""
        self.driver.find_element(By.ID, "username").send_keys("testuser")
        self.driver.find_element(By.ID, "password").send_keys("123")
        self.driver.find_element(By.ID, "loginBtn").click()
        
        password_error = WebDriverWait(self.driver, 5).until(
            EC.visibility_of_element_located((By.ID, "passwordError"))
        )
        assert "Password must be at least 6 characters" in password_error.text

    def test_invalid_credentials(self):
        """Negative Test: Verify error message for wrong credentials"""
        self.driver.find_element(By.ID, "username").send_keys("wronguser")
        self.driver.find_element(By.ID, "password").send_keys("wrongpassword")
        self.driver.find_element(By.ID, "loginBtn").click()
        
        error_msg = WebDriverWait(self.driver, 5).until(
            EC.visibility_of_element_located((By.ID, "usernameError"))
        )
        assert "Invalid credentials" in error_msg.text

    def test_successful_login(self):
        """Positive Test: Verify successful login with valid credentials"""
        self.driver.find_element(By.ID, "username").send_keys("testuser")
        self.driver.find_element(By.ID, "password").send_keys("password123")
        self.driver.find_element(By.ID, "loginBtn").click()
        
        success_msg = WebDriverWait(self.driver, 5).until(
            EC.visibility_of_element_located((By.ID, "loginSuccess"))
        )
        assert "Login successful" in success_msg.text
        
    def test_navigation_to_registration(self):
        """Verify navigation link to Registration page works"""
        register_link = self.driver.find_element(By.ID, "registerLink")
        register_link.click()
        
        # Verify URL changed to register.html or verify elements on register page
        WebDriverWait(self.driver, 5).until(
            EC.url_contains("register.html")
        )
        assert "Register" in self.driver.title
