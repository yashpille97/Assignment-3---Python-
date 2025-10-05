# Define a function to calculate factorial (recursive method)
def factorial(number):
    if number <2:
        return 1
    else:
        return number * factorial(number - 1)

# Call the function with a sample number
number = int(input('Enter a number: '))
result = factorial(number)

# Print the output
print("the factorial of",number,"is:",result)
