from datetime import datetime

def calculate_age():
    # Get user's name
    name = input("What is your name? ").strip()
    
    # Get user's birth year
    try:
        birth_year = int(input("What year were you born? "))
    except ValueError:
        print("Please enter a valid year (e.g., 1990)")
        return
    
    # Get current year
    current_year = datetime.now().year
    
    # Calculate age
    age = current_year - birth_year
    
    # Display the result
    print(f"\nHello {name}!")
    print(f"Based on your birth year ({birth_year}), you are {age} years old.")

# Run the program
calculate_age()