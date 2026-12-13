import secrets
import string

MIN_PASSWORD_LENGTH = 8
SPECIAL_CHARACTERS = "!@#$%^&*()-+"


def check_password_length(password: str) -> bool:
    return len(password) >= MIN_PASSWORD_LENGTH


def check_password_lowercase(password: str) -> bool:
    return any("a" <= char <= "z" for char in password)


def check_password_uppercase(password: str) -> bool:
    return any("A" <= char <= "Z" for char in password)


def check_password_digit(password: str) -> bool:
    return any("0" <= char <= "9" for char in password)


def check_password_special_char(password: str) -> bool:
    return any(char in SPECIAL_CHARACTERS for char in password)


def check_password(password: str) -> dict[str, bool]:
    return {
        "length": check_password_length(password),
        "lowercase": check_password_lowercase(password),
        "uppercase": check_password_uppercase(password),
        "digit": check_password_digit(password),
        "special": check_password_special_char(password),
    }


def check_password_strength(checks: dict[str, bool]) -> str:
    count = sum(checks.values())

    if count == 5:
        return "strong"
    elif 3 <= count <= 4:
        return "medium"
    else:
        return "weak"


def get_password_recommendations(checks: dict[str, bool]) -> list[str]:
    recommendations = []

    if not checks["length"]:
        recommendations.append(f"Use at least {MIN_PASSWORD_LENGTH} characters")

    if not checks["lowercase"]:
        recommendations.append("Include at least one lowercase letter")

    if not checks["uppercase"]:
        recommendations.append("Include at least one uppercase letter")

    if not checks["digit"]:
        recommendations.append("Include at least one digit")

    if not checks["special"]:
        recommendations.append(
            f"Include at least one special character ({SPECIAL_CHARACTERS})"
        )

    return recommendations


def generate_password(length: int, characters: str) -> str:
    if length < MIN_PASSWORD_LENGTH:
        raise ValueError(
            f"Password length should be at least {MIN_PASSWORD_LENGTH} characters"
        )

    if not characters:
        raise ValueError("Character set cannot be empty")

    password = "".join(secrets.choice(characters) for _ in range(length))
    return password


def get_password_characters(
    include_lowercase: bool,
    include_uppercase: bool,
    include_digits: bool,
    include_special: bool,
) -> str:
    characters = ""
    if include_lowercase:
        characters += string.ascii_lowercase
    if include_uppercase:
        characters += string.ascii_uppercase
    if include_digits:
        characters += string.digits
    if include_special:
        characters += SPECIAL_CHARACTERS
    return characters


def ask_yes_no(question: str) -> bool:
    while True:
        answer = input(question).strip().lower()

        if answer == "y":
            return True
        elif answer == "n":
            return False
        else:
            print("Please answer with 'y' or 'n'.")


def ask_password_length() -> int:
    while True:
        try:
            length = int(
                input(
                    f"Enter the desired password length (minimum {MIN_PASSWORD_LENGTH}): "
                )
            )
            if length < MIN_PASSWORD_LENGTH:
                print(
                    f"Password length should be at least {MIN_PASSWORD_LENGTH} characters."
                )
            else:
                return length
        except ValueError:
            print("Please enter a valid integer.")


def main() -> None:
    while True:
        length = ask_password_length()
        include_lowercase = ask_yes_no("Include lowercase letters? (y/n): ")
        include_uppercase = ask_yes_no("Include uppercase letters? (y/n): ")
        include_digits = ask_yes_no("Include digits? (y/n): ")
        include_special = ask_yes_no("Include special characters? (y/n): ")

        characters = get_password_characters(
            include_lowercase, include_uppercase, include_digits, include_special
        )
        if not characters:
            print("No character types selected. Cannot generate password.")
            continue

        password = generate_password(length, characters)
        print(f"Generated password: {password}")

        checks = check_password(password)

        strength = check_password_strength(checks)
        print(f"Password is {strength}")

        recommendations = get_password_recommendations(checks)
        if recommendations:
            print("Password recommendations:")
            for recommendation in recommendations:
                print(f"- {recommendation}")

        ask_to_generate_another = ask_yes_no(
            "Do you want to generate another password? (y/n): "
        )
        if not ask_to_generate_another:
            print("Thank you for using the password generator!")
            break


if __name__ == "__main__":
    main()
