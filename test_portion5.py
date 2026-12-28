import inspect
import re
import string

from app import SYMBOLS, generate_password

results = []


def check(name, passed, hint):
    results.append(passed)
    if passed:
        print("PASS " + name)
    else:
        print("FAIL " + name)
        print("  Hint: " + hint)


def kind(char):
    if char in string.ascii_lowercase:
        return "lower"
    if char in string.ascii_uppercase:
        return "upper"
    if char in string.digits:
        return "digit"
    return "symbol"


RUNS = 500

check(
    "Returns a string",
    isinstance(generate_password(), str),
    "Your function must return one string, using return ''.join(...)",
)

good_length = all(
    len(generate_password(n)) == n
    for n in range(4, 65)
    for _ in range(3)
)
check(
    "Length is always correct (4 to 64)",
    good_length,
    "Check your while loop condition: while len(password_chars) < length",
)

all_types = True
for _ in range(RUNS):
    kinds = {kind(c) for c in generate_password(4)}
    if kinds != {"lower", "upper", "digit", "symbol"}:
        all_types = False
        break
check(
    "Always has one of every chosen type (length 4)",
    all_types,
    "Step 1 must add one character from EVERY group before the while loop",
)

no_symbols = all(
    kind(c) != "symbol"
    for _ in range(RUNS)
    for c in generate_password(12, use_symbols=False)
)
check(
    "Unticked types never appear",
    no_symbols,
    "Only use the groups returned by get_character_groups",
)

first_kinds = {kind(generate_password(16)[0]) for _ in range(RUNS)}
check(
    "Shuffled (first character is not always the same type)",
    len(first_kinds) == 4,
    "Add secrets.SystemRandom().shuffle(password_chars) before the return",
)

check(
    "Passwords are different each time",
    len({generate_password(16) for _ in range(200)}) == 200,
    "Make sure the characters are picked randomly each time",
)

source = inspect.getsource(generate_password)
uses_bad_random = re.search(
    r"\brandom\.(choice|choices|shuffle|randint|sample)",
    source,
)
check(
    "Uses secrets (NOT the random library)",
    uses_bad_random is None and "secrets" in source,
    "The random library is predictable. Use secrets.choice and secrets.SystemRandom().shuffle",
)

check(
    "Has a for loop and a while loop",
    "for " in source and "while " in source,
    "Step 1 uses a for loop. Step 2 uses a while loop",
)

print()
print("RESULT: " + str(sum(results)) + " of " + str(len(results)) + " checks passed")
if all(results):
    print("Portion 5 is complete. Well done!")