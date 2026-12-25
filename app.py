import secrets
import string

MIN_LENGTH = 8
MAX_LENGTH = 64
DEFAULT_LENGTH = 16
MAX_SCORE = 7
SYMBOLS = "!@#$%^&*()-_=+[]{}|;:',.<>?/`~"

SECURITY_TIPS = [
    "Use atleast 12 charaters. Longer is stronger.",
    "Never reuse passwords on two sites.",
    "Use a password manager so you don't have to remember them.",
    "Turn on two-factor authentication (2FA) wherever you can.",
    "Never share your passwords, not even with your friends.",
    "Avoid names, birthdays and pet names. Attckers try those first.",
    "Change your passwords straight away if a site says ."
]