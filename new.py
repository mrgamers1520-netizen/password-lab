def convert_text(text):
    # Convert the text to all uppercase
    upper_text = text.upper()
    
    # Convert the text to all lowercase
    lower_text = text.lower()
    
    # Return both versions
    return upper_text, lower_text

# Example usage:
upper, lower = convert_text("Hello World")
print(upper)  # Output: HELLO WORLD
print(lower)  # Output: hello world
import random
import string

# 1. Generate a random number between 0 and 100
random_number = random.randint(0, 100)

# 2. Generate a random symbol (e.g., !, @, #, $, %)
random_symbol = random.choice(string.punctuation)

# 3. Generate random text (e.g., 8 random letters)
random_text = ''.join(random.choices(string.ascii_letters, k=8))

# 4. Generate a random mix of numbers, symbols, and text together
all_characters = string.ascii_letters + string.digits + string.punctuation
random_mix = ''.join(random.choices(all_characters, k=12))

print("Number (0-100):", random_number)
print("Symbol:", random_symbol)
print("Text:", random_text)
print("Mixed:", random_mix)
# Generate numbers from 1 to 105
for num in range(1, 106):
    # Convert the number into text (a string)
    number_text = str(num)
    
    # Get the size (number of characters) of the text
    size = len(number_text)
    
    # Use conditions to check the size
    if size == 1:
        print(f"'{number_text}' has 1 digit (Small)")
    elif size == 2:
        print(f"'{number_text}' has 2 digits (Medium)")
    else:
        print(f"'{number_text}' has {size} digits (Large)")
# Sample generated text
generated_texts = ["HELLO", "world", "Python3", "123"]

# Loop through each generated text
for text in generated_texts:
    # Check the case using conditions
    if text.isupper():
        print(f"'{text}' is in UPPERCASE")
    elif text.islower():
        print(f"'{text}' is in lowercase")
    else:
        print(f"'{text}' is mixed case or has no letters")
