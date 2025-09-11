# Get input from user
number = int(input("Enter a number: "))

print(f"\nMultiplication table for {number}:")
print("-" * 25)

# Print multiplication table up to 12
for i in range(1, 13):
    result = number * i
    print(f"{number} × {i} = {result}")

# Enhanced multiplication table program
number = int(input("Enter a number: "))

print(f"\n{' Multiplication Table ':-^30}")
print(f"{'For number:':<15} {number}")
print("-" * 30)

for i in range(1, 13):
    print(f"{number:>2} × {i:>2} = {number * i:>3}")

print("-" * 30)

