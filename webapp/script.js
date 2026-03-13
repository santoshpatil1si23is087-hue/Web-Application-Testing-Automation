// Utility function to clear errors
function clearErrors() {
    const errorMessages = document.querySelectorAll('.error-message');
    errorMessages.forEach(el => el.innerText = '');
    
    const inputs = document.querySelectorAll('input');
    inputs.forEach(el => el.classList.remove('input-error'));
    
    // Hide success messages
    const successMessages = document.querySelectorAll('.success-message');
    successMessages.forEach(el => el.style.display = 'none');
}

// Utility function to show error
function showError(inputId, errorId, message) {
    document.getElementById(errorId).innerText = message;
    document.getElementById(inputId).classList.add('input-error');
}

// Login form validation
function validateLoginForm(event) {
    event.preventDefault(); // Prevent actual submission for testing sandbox
    clearErrors();
    
    let isValid = true;
    const username = document.getElementById('username').value.trim();
    const password = document.getElementById('password').value.trim();
    
    if (username === '') {
        showError('username', 'usernameError', 'Username is required');
        isValid = false;
    } else if (username.length < 3) {
        showError('username', 'usernameError', 'Username must be at least 3 characters');
        isValid = false;
    }
    
    if (password === '') {
        showError('password', 'passwordError', 'Password is required');
        isValid = false;
    } else if (password.length < 6) {
        showError('password', 'passwordError', 'Password must be at least 6 characters');
        isValid = false;
    }
    
    // Simulate successful login logic 
    if (isValid) {
        if (username === 'testuser' && password === 'password123') {
            document.getElementById('loginSuccess').style.display = 'block';
            document.getElementById('loginSuccess').innerText = 'Login successful! Welcome back, ' + username + '.';
            document.getElementById('loginForm').reset();
        } else {
            // For testing negative scenarios with incorrect credentials
            showError('username', 'usernameError', 'Invalid credentials');
            showError('password', 'passwordError', 'Invalid credentials');
        }
    }
    
    return false; // Prevent form processing
}

// Registration form validation
function validateRegisterForm(event) {
    event.preventDefault(); // Prevent actual submission for testing sandbox
    clearErrors();
    
    let isValid = true;
    const username = document.getElementById('regUsername').value.trim();
    const email = document.getElementById('regEmail').value.trim();
    const password = document.getElementById('regPassword').value.trim();
    const confirmPassword = document.getElementById('regConfirmPassword').value.trim();
    const terms = document.getElementById('termsCheck').checked;
    
    if (username === '') {
        showError('regUsername', 'regUsernameError', 'Username is required');
        isValid = false;
    } else if (username.length < 4) {
        showError('regUsername', 'regUsernameError', 'Username must be at least 4 characters');
        isValid = false;
    }
    
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (email === '') {
        showError('regEmail', 'regEmailError', 'Email is required');
        isValid = false;
    } else if (!emailRegex.test(email)) {
        showError('regEmail', 'regEmailError', 'Please enter a valid email address');
        isValid = false;
    }
    
    if (password === '') {
        showError('regPassword', 'regPasswordError', 'Password is required');
        isValid = false;
    } else if (password.length < 8) {
        showError('regPassword', 'regPasswordError', 'Password must be at least 8 characters');
        isValid = false;
    }
    
    if (confirmPassword === '') {
        showError('regConfirmPassword', 'regConfirmPasswordError', 'Please confirm your password');
        isValid = false;
    } else if (password !== confirmPassword) {
        showError('regConfirmPassword', 'regConfirmPasswordError', 'Passwords do not match');
        isValid = false;
    }
    
    if (!terms) {
        document.getElementById('termsError').innerText = 'You must agree to the terms and conditions';
        isValid = false;
    }
    
    if (isValid) {
        document.getElementById('registerSuccess').style.display = 'block';
        document.getElementById('registerForm').reset();
    }
    
    return false; // Prevent form processing
}
