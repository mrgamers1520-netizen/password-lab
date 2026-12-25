import random
import string


def convert_text(text):
    """Return the uppercase and lowercase versions of text."""
    return text.upper(), text.lower()


def generate_random_number(minimum=0, maximum=100):
    """Return a random integer between minimum and maximum, inclusive."""
    if minimum > maximum:
        raise ValueError("minimum cannot be greater than maximum")
    return random.randint(minimum, maximum)


def generate_random_symbol():
    """Return one random punctuation symbol."""
    return random.choice(string.punctuation)


def generate_random_text(length=8):
    """Return random letters with the requested length."""
    if length < 0:
        raise ValueError("length cannot be negative")
    return "".join(random.choices(string.ascii_letters, k=length))


def generate_random_mix(length=12):
    """Return random letters, digits, and symbols with the requested length."""
    if length < 0:
        raise ValueError("length cannot be negative")
    characters = string.ascii_letters + string.digits + string.punctuation
    return "".join(random.choices(characters, k=length))


def classify_number(number):
    """Classify a number by its digit count."""
    number_text = str(number)
    size = len(number_text)
    if size == 1:
        return number_text, "1 digit (Small)"
    if size == 2:
        return number_text, "2 digits (Medium)"
    return number_text, f"{size} digits (Large)"


def classify_text(text):
    """Classify text by letter case."""
    if text.isupper():
        return "UPPERCASE"
    if text.islower():
        return "lowercase"
    return "mixed case or has no letters"


def main():
    upper, lower = convert_text("Hello World")
    print(upper)
    print(lower)

    print("Number (0-100):", generate_random_number())
    print("Symbol:", generate_random_symbol())
    print("Text:", generate_random_text())
    print("Mixed:", generate_random_mix())

    for number in range(1, 106):
        number_text, description = classify_number(number)
        print(f"'{number_text}' has {description}")

    for text in ["HELLO", "world", "Python3", "123"]:
        print(f"'{text}' is {classify_text(text)}")


if __name__ == "__main__":
    main()
