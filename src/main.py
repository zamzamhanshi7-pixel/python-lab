from utils import square, is_even, celsius_to_fahrenheit

number = float(input("Enter a number: "))

print("Square:", square(number))

if is_even(number):
    print("The number is even.")
else:
    print("The number is odd.")

print("Fahrenheit:", celsius_to_fahrenheit(number))

from utils import square, is_even, celsius_to_fahrenheit, greet

# Call the greet function
print(greet("User"))

# (Keep your existing Part C calculation code here)