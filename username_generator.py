import random

def generate_usernames(first_name, last_name):
    """
    Generates a list of potential usernames based on a first and last name.
    """
    # Ensure names are clean (no extra spaces) and lowercase for consistency
    first = first_name.strip().lower()
    last = last_name.strip().lower()
    
    # Generate random numbers for variety
    num1 = random.randint(10, 99)
    num2 = random.randint(100, 999)
    
    # Create a list of different username formats
    usernames = [
        # Format: jdoe
        f"{first[0]}{last}",
        # Format: johnd
        f"{first}{last[0]}",
        # Format: doe.john
        f"{last}.{first}",
        # Format: jdoe87
        f"{first[0]}{last}{num1}",
        # Format: johndoe123
        f"{first}{last}{num2}",
        # Format: John_Doe
        f"{first_name.capitalize()}_{last_name.capitalize()}"
    ]
    
    # Ensure usernames are within a reasonable length (e.g., max 12 characters)
    # and remove duplicates
    valid_usernames = set()
    for user in usernames:
        valid_usernames.add(user[:12])
        
    return list(valid_usernames)

if __name__ == "__main__":
    print("--- Username Generator ---")
    
    # Get user input
    f_name = input("Enter your first name: ")
    l_name = input("Enter any numbers you want in username: ")
    
    # Validate input
    if not f_name or not l_name:
        print("Error: Both first and last names are required.")
    else:
        # Generate and print the usernames
        generated_users = generate_usernames(f_name, l_name)
        print("\nHere are some suggested usernames:")
        for username in generated_users:
            print(f"  - {username}")

