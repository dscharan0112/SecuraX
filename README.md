# SecuraX

## Overview

SecuraX is an integrated cybersecurity platform that provides a simple and user-friendly interface for performing essential security tasks. Developed using Python and Streamlit, the application brings together multiple security features, including password strength analysis, file integrity verification using SHA-256 hashing, secure file encryption and decryption, and URL security analysis within a single platform. By integrating these functionalities, SecuraX demonstrates the practical application of cryptography, hashing, and security analysis techniques while maintaining a clean, modular, and user-friendly design.

---

## Features

### Password Strength Checker
- Evaluates password strength based on security best practices.
- Checks for:
  - Minimum password length
  - Uppercase letters
  - Lowercase letters
  - Numbers
  - Special characters
- Displays a security score and improvement suggestions.

### File Integrity Checker
- Generates SHA-256 hashes for uploaded files.
- Verifies file integrity by comparing generated and original hashes.
- Detects whether a file has been modified.

### AES File Encryption & Decryption
- Encrypts files using the Fernet (AES-based) encryption algorithm.
- Securely decrypts encrypted files using a secret key.
- Protects sensitive files from unauthorized access.

### URL Security Scanner
- Analyzes URLs for potential security risks.
- Detects:
  - Missing HTTPS
  - IP-based URLs
  - Suspicious keywords
  - Excessive subdomains
  - Unusually long URLs
- Generates a risk score and security verdict.

---

## Technologies Used

- Python
- Streamlit
- Cryptography (Fernet)
- hashlib
- re
- os

---

## Project Structure

```text
SecuraX/
│
├── assets/
├── database/
├── keys/
│   └── secret.key
│
├── modules/
│   ├── password_checker.py
│   ├── file_integrity.py
│   ├── encryption.py
│   └── url_scanner.py
│
├── reports/
├── sample_files/
│
├── app.py
├── README.md
├── requirements.txt
└── .gitignore
```

---

## Installation

### 1. Clone the repository

```bash
git clone <repository-url>
```

### 2. Navigate to the project directory

```bash
cd SecuraX
```

### 3. Install the required dependencies

```bash
pip install -r requirements.txt
```

### 4. Launch the application

```bash
streamlit run app.py
```

---

## Author

**Devi Sai Charan**

Bachelor of Technology (B.Tech)  
Computer Science Engineering