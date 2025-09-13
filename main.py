# QUESTION 1
def classify_number(num):
    """Classify an integer as Positive, Negative, or Zero."""
    if num > 0:
        return "Positive"
    elif num < 0:
        return "Negative"
    else:
        return "Zero"

# Prompt user until valid integer is entered
while True:
    try:
        number = int(input("Enter an integer: "))
        print("Result:", classify_number(number))
        break
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
# QUESTION2
def calculate_average(*args):
    """
    Calculate the average of given numbers.

    Parameters:
        *args (float or int): A variable number of numeric arguments.

    Returns:
        float: The average of the input numbers, or 0 if no numbers are provided.
    """
    if len(args) == 0:
        return 0
    return sum(args) / len(args)


# Demo
print("Average:", calculate_average(10, 20, 30, 40))
# QUESTION 3
while True:
    try:
        num = int(input("Enter a number: "))
        print("You entered:", num)
        break
    except ValueError:
        print("Error: Please enter a valid number!")
# QUESTION 4
# Writing names to names.txt and reading them back

names = ["Alice", "Bob", "Charlie", "Diana"]

# Write names to file
with open("names.txt", "w") as file:
    for name in names:
        file.write(name + "\n")

# Read and print names
with open("names.txt", "r") as file:
    for line in file:
        print(line.strip())
# QUESTION 5
# Convert Celsius to Fahrenheit using lambda and map

celsius = [0, 20, 30, 40, 100]
fahrenheit = list(map(lambda c: c * 9/5 + 32, celsius))

print("Celsius:", celsius)
print("Fahrenheit:", fahrenheit)
# QUESTION 6
# Division function with error handling

def divide_numbers(numerator, denominator):
    try:
        return numerator / denominator
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
    except TypeError:
        print("Error: Both numerator and denominator must be numbers.")

# Demo
print(divide_numbers(10, 2))
print(divide_numbers(10, 0))
print(divide_numbers(10, "a"))
# QUESTION 7
# Custom Exception Example

class NegativeNumberError(Exception):
    """Raised when a negative number is encountered."""
    pass

def check_positive(number):
    if number < 0:
        raise NegativeNumberError("Negative numbers are not allowed!")
    print(f"{number} is positive.")

# Demo
try:
    check_positive(-5)
except NegativeNumberError as e:
    print("Caught exception:", e)
# QUESTION 8
import random

# Generate 10 random numbers between 1 and 100
numbers = [random.randint(1, 100) for _ in range(10)]
average = sum(numbers) / len(numbers)

print("Random Numbers:", numbers)
print("Average:", average)
# QUESTION 9
import re

text = "Contact us at alice@example.com or bob@test.org."
date = "2025-09-13"
sample_str = "Hello world, hello everyone!"
split_str = "Hello@World#Python-123"

# I. Extract emails
emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-z]{2,}", text)
print("Emails:", emails)

# II. Validate date (YYYY-MM-DD)
if re.match(r"^\d{4}-\d{2}-\d{2}$", date):
    print("Valid date:", date)
else:
    print("Invalid date")

# III. Replace a word
replaced = re.sub(r"\bhello\b", "hi", sample_str, flags=re.IGNORECASE)
print("Replaced String:", replaced)

# IV. Split by non-alphanumeric
split_result = re.split(r"\W+", split_str)
print("Split Result:", split_result)
# QUESTION 10
import socket

def start_server():
    host = "127.0.0.1"
    port = 65432

    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.bind((host, port))
        server.listen()
        print("Server listening...")
        conn, addr = server.accept()
        with conn:
            print("Connected by", addr)
            conn.sendall(b"Hello from server!")

if __name__ == "__main__":
    start_server()
# QUESTION 11
import requests

response = requests.get("https://jsonplaceholder.typicode.com/posts/1")

if response.status_code == 200:
    print(response.json())
else:
    print("Failed to retrieve data")
