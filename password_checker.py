import re

passwords = ["abc123", "password", "letmein", "Secure123!", "P@ssw0rd"]

for password in passwords:
    if len(password) < 8:
        print(password + " - TOO WEAK (too short)")
    elif not re.search("[A-Z]", password):
        print(password + " - TOO WEAK (needs uppercase)")
    elif not re.search("[0-9]", password):
        print(passwprd + " - TOO WEAK (needs a number)")
    elif not re.search("[!@#$%^&*]", password):
        print(password + " - TOO WEAK (needs special character)")
    else:
        print(password + " - STRONG✅")
