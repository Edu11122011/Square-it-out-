# Get user input for range
start = int(input("Enter the start of the range: "))
end = int(input("Enter the end of the range: "))

# Generate list of square values
squares = [x**2 for x in range(start, end + 1)]

# Separate into odd and even squares
even_squares = [num for num in squares if num % 2 == 0]
odd_squares = [num for num in squares if num % 2 != 0]

# Display results
print(f"\nAll square values: {squares}")
print(f"Even square values: {even_squares}")
print(f"Odd square values: {odd_squares}")