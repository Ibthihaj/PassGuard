
import getpass
def check_length(pw):
    if len(pw) >= 12:
        return 2
    elif len(pw) >= 8:
        return 1
    else:
        return 0


def check_lowercase(pw):
    return any(c.islower() for c in pw)


def check_uppercase(pw):
    return any(c.isupper() for c in pw)


def check_digit(pw):
    return any(c.isdigit() for c in pw)


def check_symbol(pw):
    return any(not c.isalnum() for c in pw)


def check_password(pw):
    score = check_length(pw)

    if check_lowercase(pw):
        score += 1

    if check_uppercase(pw):
        score += 1

    if check_digit(pw):
        score += 1

    if check_symbol(pw):
        score += 1

    print("\nPassword Strength Checker")
    print("-------------------------")

    if score <= 2:
        print("Strength: Weak")
    elif score <= 4:
        print("Strength: Medium")
    else:
        print("Strength: Strong")

    print("\nSuggestions:")

    if len(pw) < 12:
        print("- Use at least 12 characters")

    if not check_lowercase(pw):
        print("- Add at least one lowercase letter")

    if not check_uppercase(pw):
        print("- Add at least one uppercase letter")

    if not check_digit(pw):
        print("- Add at least one digit")

    if not check_symbol(pw):
        print("- Add at least one symbol")

password = getpass.getpass("Enter your password: ")

check_password(password)
