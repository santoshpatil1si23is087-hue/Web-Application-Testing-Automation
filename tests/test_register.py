import os
import time
import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

@pytest.mark.usefixtures("setup")
class TestRegister:
    """Test suite for the Registration Page"""

    def setup_method(self):
        """Navigate to the register page before each test"""
        curr_dir = os.path.dirname(os.path.abspath(__file__))
        file_path = os.path.join(curr_dir, '..', 'webapp', 'register.html')
        self.driver.get(f"file:///{file_path}")
        self.driver.maximize_window()
        time.sleep(1)

    def test_ui_elements_visibility(self):
        """Test if all necessary UI elements on the register page are visible"""
        assert self.driver.find_element(By.ID, "regUsername").is_displayed()
        assert self.driver.find_element(By.ID, "regEmail").is_displayed()
        assert self.driver.find_element(By.ID, "regPassword").is_displayed()
        assert self.driver.find_element(By.ID, "regConfirmPassword").is_displayed()
        assert self.driver.find_element(By.ID, "termsCheck").is_displayed()
        assert self.driver.find_element(By.ID, "registerBtn").is_displayed()

    def test_empty_form_validation(self):
        """Negative Test: Verify validation messages for an empty form submission"""
        self.driver.find_element(By.ID, "registerBtn").click()
        
        username_error = WebDriverWait(self.driver, 5).until(
            EC.visibility_of_element_located((By.ID, "regUsernameError"))
        )
        
        assert "Username is required" in username_error.text
        assert "Email is required" in self.driver.find_element(By.ID, "regEmailError").text
        assert "Password is required" in self.driver.find_element(By.ID, "regPasswordError").text
        assert "You must agree to the terms" in self.driver.find_element(By.ID, "termsError").text

    def test_invalid_email_format(self):
        """Negative Test: Verify validation for invalid email format"""
        self.driver.find_element(By.ID, "regUsername").send_keys("newuser")
        self.driver.find_element(By.ID, "regEmail").send_keys("invalid-email")
        
        # Scroll to button and click
        reg_btn = self.driver.find_element(By.ID, "registerBtn")
        self.driver.execute_script("arguments[0].scrollIntoView(true);", reg_btn)
        time.sleep(0.5)
        reg_btn.click()
        
        email_error = WebDriverWait(self.driver, 5).until(
            EC.visibility_of_element_located((By.ID, "regEmailError"))
        )
        # Give it a tiny bit of time to make sure the text is populated in the DOM
        time.sleep(0.5)
        assert "valid email address" in email_error.text

    def test_password_mismatch(self):
        """Negative Test: Verify validation when passwords do not match"""
        self.driver.find_element(By.ID, "regUsername").send_keys("newuser")
        self.driver.find_element(By.ID, "regEmail").send_keys("user@example.com")
        self.driver.find_element(By.ID, "regPassword").send_keys("password123")
        self.driver.find_element(By.ID, "regConfirmPassword").send_keys("password456")
        
        # Scroll to button and click
        reg_btn = self.driver.find_element(By.ID, "registerBtn")
        self.driver.execute_script("arguments[0].scrollIntoView(true);", reg_btn)
        time.sleep(0.5)
        reg_btn.click()
        
        confirm_error = WebDriverWait(self.driver, 5).until(
            EC.visibility_of_element_located((By.ID, "regConfirmPasswordError"))
        )
        assert "Passwords do not match" in confirm_error.text

    def test_successful_registration(self):
        """Positive Test: Verify successful registration with valid data and accepted terms"""
        self.driver.find_element(By.ID, "regUsername").send_keys("newuser123")
        self.driver.find_element(By.ID, "regEmail").send_keys("newuser@example.com")
        self.driver.find_element(By.ID, "regPassword").send_keys("StrongPass123")
        self.driver.find_element(By.ID, "regConfirmPassword").send_keys("StrongPass123")
        
        # Click checkbox and register
        terms_check = self.driver.find_element(By.ID, "termsCheck")
        self.driver.execute_script("arguments[0].click();", terms_check)
        
        reg_btn = self.driver.find_element(By.ID, "registerBtn")
        self.driver.execute_script("arguments[0].scrollIntoView(true);", reg_btn)
        time.sleep(0.5)
        reg_btn.click()
        
        success_msg = WebDriverWait(self.driver, 5).until(
            EC.visibility_of_element_located((By.ID, "registerSuccess"))
        )
        assert "Registration successful" in success_msg.text
