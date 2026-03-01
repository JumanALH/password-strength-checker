# 🔐 Password Strength Checker

A Python tool that checks how strong your password is on a scale of 1-10, based on entropy calculation, and checks if it has been leaked in known data breaches using the Have I Been Pwned API.

## Features
- Entropy-based strength scoring (1-10 scale)
- Checks password length and character variety
- Data breach detection via Have I Been Pwned API (k-anonymity model)
- Color-coded terminal output

## Screenshot
![Demo](screenshots/PASSPRO.png)

## Installation
```bash
cd password-strength-checker
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

## Usage
```bash
python3 src/main.py
```
Enter any password to check its strength, or type `exit` to quit.

## How It Works
- **Entropy Calculation**: Measures password randomness based on length and character types (lowercase, uppercase, digits, symbols)
- **Breach Check**: Uses SHA-1 hashing with k-anonymity to safely check if the password appears in known data breaches without sending the full password over the network
- **Scoring**: Every 10 bits of entropy = 1 point (max 10)

## Tech Stack
- Python 3
- `requests` — API calls
- `hashlib` — SHA-1 hashing
- `colorama` — colored terminal output

## What I Learned
- Password hashing (SHA-1)
- API integration with k-anonymity model
- Entropy and information theory basics
- Python scripting for security tools
