import re
import math
import hashlib
import requests
from colorama import init, Fore, Style
init()
COMMON_PASSWORDS = ["password", "123456", "12345678", "qwerty", "123123"]
def calculate_entropy(password):
    charset_size = 0
    if re.search(r'[a-z]', password): charset_size += 26
    if re.search(r'[A-Z]', password): charset_size += 26
    if re.search(r'[0-9]', password): charset_size += 10
    if re.search(r'[!@#$%^&*()]', password): charset_size += 32
    if charset_size == 0 or len(password) == 0: return 0
    return round(len(password) * math.log2(charset_size), 2)
def check_breach(password):
    try:
        clean_pass = password.encode('utf-8', errors='ignore')
        sha1 = hashlib.sha1(clean_pass).hexdigest().upper()
        prefix, suffix = sha1[:5], sha1[5:]
        res = requests.get(f'https://api.pwnedpasswords.com/range/{prefix}', timeout=5)
        if res.status_code == 200:
            for line in res.text.splitlines():
                h, count = line.split(':')
                if h == suffix: return int(count)
        return 0
    except: return -1
def main():
    print(f"\n{Fore.MAGENTA}🔐 Password Strength Checker (Scale 1-10){Style.RESET_ALL}")
    while True:
        password = input(f"\nEnter password (or 'exit'): ")
        if password.lower() == 'exit': break

        entropy = calculate_entropy(password)
        score = min(10, int(entropy / 10))

        print(f"📏 Length: {len(password)}")
        print(f"🔢 Entropy: {entropy} bits")
        print(f"📊 Score: {score}/10")

        breach = check_breach(password)
        if breach > 0: print(f"{Fore.RED}🚨 Leaked {breach} times!{Style.RESET_ALL}")
        elif breach == 0: print(f"{Fore.GREEN}✅ Safe from leaks{Style.RESET_ALL}")
if __name__ == "__main__":
    main()
