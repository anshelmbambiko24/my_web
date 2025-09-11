def simple_chatbot():
    print(" Hello! I'm a simple chatbot.")
    
    # Get user's name
    name = input("What's your name? ")
    
    # Greet user
    print(f"Nice to meet you, {name}!")
    
    # Ask about feelings
    feeling = input(f"How are you feeling today, {name}? ").lower()
    
    # Respond based on feelings
    if any(word in feeling for word in ['good', 'great', 'excellent', 'happy', 'awesome']):
        print("That's fantastic! I'm happy to hear you're doing well!")
    elif any(word in feeling for word in ['bad', 'sad', 'terrible', 'awful', 'tired']):
        print("I'm sorry you're feeling that way. Remember, tomorrow is a new day!")
        print("Is there anything I can do to help?")
    else:
        print("Thanks for sharing! I appreciate you talking with me!")
    
    print(f"Have a wonderful day, {name}! ")

# Run the chatbot
simple_chatbot()
