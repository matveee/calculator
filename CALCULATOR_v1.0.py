# Calculator
from colorama import init, Fore, Back, Style
init(autoreset=True)

# Input first and second numbers with colored backgrounds
a = float(input(Back.WHITE + Fore.LIGHTRED_EX + 'Enter the first number: '))
b = float(input(Back.WHITE + Fore.LIGHTRED_EX + 'Enter the second number: '))

# Choose the operation
operation = input(Back.WHITE + Fore.LIGHTGREEN_EX + 'Enter a mathematical operation (+, -, *, /): ')

# Logical check for operations
if operation == "+":
    print(Back.WHITE + Fore.LIGHTCYAN_EX + f"Your answer: {a + b}")
elif operation == "-":
    print(Back.WHITE + Fore.LIGHTCYAN_EX + f'Your answer: {a - b}')
elif operation == "*":
    print(Back.WHITE + Fore.LIGHTCYAN_EX + f'Your answer: {a * b}')
elif operation == "/":
    # Optional tip: You could add a check here to prevent dividing by zero!
    print(Back.WHITE + Fore.LIGHTCYAN_EX + f'Your answer: {a / b}')
else:
    # Error message if the user enters something else (like "abc")
    print(Back.WHITE + Fore.RED + 'An error occurred: Invalid operation')

# Keep the window open
input()