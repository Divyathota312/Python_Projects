def print_multiplication_table(number):
    """
    Prints the multiplication table for a given number from 1 to 10.
    """
    print(f"\n--- Multiplication Table for {number} ---")
    # Loop from 1 through 10 (inclusive)
    for i in range(1, 11):
        result = number * i
        # Print each line of the table in a clean format
        print(f"{number} x {i:2} = {result}")

if __name__ == "__main__":
    print("--- Multiplication Table Generator ---")
    
    try:
        # Get user input and convert it to an integer
        num = int(input("Enter a number to see its multiplication table: "))
        print_multiplication_table(num)
        
    except ValueError:
        # Handle cases where the user enters non-integer input
        print("\nError: Please enter a valid whole number.")

