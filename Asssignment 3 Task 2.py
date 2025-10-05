import math

# Ask the user for a number
num = float(input("Enter a number: "))

# Calculate using math module
square_root = math.sqrt(num)
natural_log = math.log(num)
sine_value = math.sin(num)

# Display the results
print("\nResults for number:" ,num )
print("Square root:" ,square_root)
print("Natural logarithm (base e): " ,natural_log)
print("Sine (in radians): " ,sine_value)
