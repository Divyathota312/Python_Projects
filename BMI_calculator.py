def calculate_bmi(weight_kg, height_m):
    """
    Calculates the Body Mass Index (BMI).
    Formula: weight (kg) / (height (m) ^ 2)
    """
    if height_m <= 0:
        return None # Cannot divide by zero or negative height
    return weight_kg / (height_m * height_m)

def get_bmi_category(bmi):
    """
    Returns the BMI category based on the calculated value.
    """
    if bmi is None:
        return "Invalid input"
    elif bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25:
        return "Normal weight"
    elif 25 <= bmi < 30:
        return "Overweight"
    else: # bmi >= 30
        return "Obesity"

if __name__ == "__main__":
    print("--- BMI (Body Mass Index) Calculator ---")
    
    try:
        # Get user input and convert it to a floating-point number
        weight = float(input("Enter your weight in kilograms (e.g., 70): "))
        height = float(input("Enter your height in meters (e.g., 1.75): "))
        
        # Calculate BMI
        bmi_value = calculate_bmi(weight, height)
        
        if bmi_value is not None:
            # Get the category
            category = get_bmi_category(bmi_value)
            
            # Print the results
            print(f"\nYour BMI is: {bmi_value:.2f}") # Format to 2 decimal places
            print(f"Category: {category}")
        else:
            print("Error: Height must be a positive number.")

    except ValueError:
        # Handle cases where the user enters non-numeric input
        print("\nError: Please enter valid numbers for weight and height.")

