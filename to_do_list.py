# A list to store all the tasks
tasks = []

def display_menu():
    """Prints the main menu options."""
    print("\n--- To-Do List Menu ---")
    print("1. View all tasks")
    print("2. Add a new task")
    print("3. Delete a task")
    print("4. Exit")
    print("-----------------------")

def view_tasks():
    """Displays all current tasks."""
    print("\n--- Your Tasks ---")
    if not tasks:
        print("Your to-do list is empty.")
    else:
        # Enumerate provides an index and the item
        for index, task in enumerate(tasks, start=1):
            print(f"{index}. {task}")
    print("------------------")

def add_task():
    """Adds a new task to the list."""
    task = input("Enter the new task: ")
    if task: # Make sure the user actually entered something
        tasks.append(task)
        print(f"Task '{task}' added successfully!")
    else:
        print("Cannot add an empty task.")

def delete_task():
    """Deletes a task from the list by its number."""
    view_tasks() # Show tasks first so the user knows which number to pick
    
    if not tasks:
        return # Can't delete if there are no tasks

    try:
        task_num_to_delete = int(input("Enter the number of the task to delete: "))
        
        # Check if the number is valid
        if 1 <= task_num_to_delete <= len(tasks):
            # Adjust for 0-based index (user enters 1, list index is 0)
            removed_task = tasks.pop(task_num_to_delete - 1)
            print(f"Task '{removed_task}' has been deleted.")
        else:
            print("Invalid task number. Please try again.")
            
    except ValueError:
        print("Invalid input. Please enter a number.")

def main():
    """The main function to run the application loop."""
    while True:
        display_menu()
        choice = input("Enter your choice (1-4): ")
        
        if choice == '1':
            view_tasks()
        elif choice == '2':
            add_task()
        elif choice == '3':
            delete_task()
        elif choice == '4':
            print("Exiting the To-Do List. Goodbye!")
            break # Exit the while loop
        else:
            print("Invalid choice. Please enter a number between 1 and 4.")

# This ensures the main function is called only when the script is executed directly
if __name__ == "__main__":
    main()
