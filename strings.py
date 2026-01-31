# Original string for demonstration
text = "  Hello World  "
numeric_text = "12345"
alpha_text = "Hello"
alnum_text = "Hello123"
comma_separated = "Hello,World,Python"

# 1. lower() - Convert to lowercase
print(text.lower())  # "  hello world  "

# 2. upper() - Convert to uppercase
print(text.upper())  # "  HELLO WORLD  "

# 3. capitalize() - Capitalize first character
print(text.capitalize())  # "  hello world  "

# 4. title() - Title case
print(text.title())  # "  Hello World  "

# 5. strip() - Remove leading and trailing whitespace
print(text.strip())  # "Hello World"

# 6. lstrip() - Remove leading whitespace
print(text.lstrip())  # "Hello World  "

# 7. rstrip() - Remove trailing whitespace
print(text.rstrip())  # "  Hello World"

# 8. split() - Split into a list
print(comma_separated.split(','))  # ['Hello', 'World', 'Python']

# 9. join() - Join list into a string
words = ['Hello', 'World', 'Python']
print(','.join(words))  # "Hello,World,Python"

# 10. replace() - Replace a substring
print(text.replace("World", "Python"))  # "  Hello Python  "

# 11. find() - Find a substring
print(text.find("World"))  # 8

# 12. startswith() - Check if string starts with a substring
print(text.startswith("  Hello"))  # True

# 13. endswith() - Check if string ends with a substring
print(text.endswith("World  "))  # True

# 14. isdigit() - Check if all characters are digits
print(numeric_text.isdigit())  # True

# 15. isalpha() - Check if all characters are alphabetic
print(alpha_text.isalpha())  # True

# 16. isalnum() - Check if all characters are alphanumeric
print(alnum_text.isalnum())  # True

# 17. zfill() - Pad with zeros to fill width
print(numeric_text.zfill(8))  # "00012345"

# 18. count() - Count occurrences of a substring
print(text.count("l"))  # 3

# 19. casefold() - Case-insensitive lowercase
print(text.casefold())  # "  hello world  "

# 20. center() - Center string with padding
print(text.strip().center(20, '-'))  # "---Hello World----"

#Escaping sequences in python
# Using escape sequences in Python
print("Single quote: \'")       # Single quote
print("Double quote: \"")       # Double quote
print("Backslash: \\")          # Backslash
print("Newline:\nHello World")  # Newline
print("Tab:\tHello World")      # Tab
print("Unicode:\u00A9 2024")    # Unicode character ©
print("Hexadecimal:\x41")       # Hexadecimal for 'A'
print("Octal:\101")             # Octal for 'A'
