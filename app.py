import secrets
import string

MIN_LENGTH = 8
MAX_LENGTH = 64
DEFAULT_LENGTH = 15
MAX_SCORE = 7
SYMBOLS = "!@#$%^&"

SECURITY_TIPS = [
    "Use atleast 12 charaters. Longer is stronger.",
    "Never reuse passwords on two sites.",
    "Use a password manager so you don't have to remember them.",
    "Turn on two-factor authentication (2FA) wherever you can.",
    "Never share your passwords, not even with your friends.",
    "Avoid names, birthdays and pet names. Attckers try those first.",
    "Change your passwords straight away if a site says ."
]
def get_character_groups(use_lower, use_upper, use_numbers, use_symbols):
    groups = []
    if use_lower:
        groups.append(string.ascii_lowercase)
    if use_upper:
        groups.append(string.ascii_uppercase)
    if use_numbers:
        groups.append(string.digits)
    if use_symbols:
        groups.append(SYMBOLS)
    return groups
def generate_password(length=12, use_lower=True, use_upper=True, use_numbers=True, use_symbols=True):
    groups = get_character_groups(use_lower, use_upper, use_numbers, use_symbols)
    pool = "".join(groups)
    password_chars = []
    # 1. One character from every chosen group
    for group in groups:
        password_chars.append(secrets.choice(group))
    # 2. Fill the rest up to the length
    while len(password_chars) < length:
        password_chars.append(secrets.choice(pool))
    # 3. Shuffle the order
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)