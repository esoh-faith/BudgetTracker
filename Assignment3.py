#Building on assignment 2, this program introduces functions to organize the code into reusable blocks. Each menu option is handled by a separate function, improving readability and maintainability.

print("Welcome to Budget Tracker by RoboFaith!!") #Welcome message
def show_menu(): # function to display the menu options
    print("\nPlease select one option from the menu below:")
    print("1. Add income")
    print("2. Add expense")
    print("3. List transactions")
    print("4. Show summary")
    print("0. Exit Menu")

def add_income(): # function to handle adding income
    print("You selected 'Add income - Coming soon'.")

def add_expense(): # function to handle adding expense
    print("You selected 'Add expense - Coming soon'.")

def list_transactions(): # function to handle listing transactions
    print("You selected 'List transactions - Coming soon'.")

def show_summary(): # function to handle showing summary
    print("You selected 'Show summary - Coming soon'.")
    
def main(): # main function to run the program
    while True:
        show_menu()
        input_choice = input("Enter your choice (0-4):") #request user to input their preferred option from the menu

        if not input_choice.isnumeric():  #ensures that the user inputs a number
            print("Invalid input. Please enter a number between 0 and 4.") #displays an error message if the user inputs a non-numeric value
        else:
            input_choice = int(input_choice) #converts the input to an integer

            if input_choice < 0 or input_choice > 4:
                print("Invalid choice. Please enter a number between 0 and 4.") #displays an error message if the user inputs a number outside the valid range (0-4)

            elif input_choice == 1: 
                add_income() #calls the add_income function
            elif input_choice == 2:
                add_expense() #calls the add_expense function
            elif input_choice == 3:
                list_transactions() #calls the list_transactions function
            elif input_choice == 4:
                show_summary() #calls the show_summary function
            elif input_choice == 0:
                print("Exiting your Budget Tracker by RoboFaith. Goodbye!") #displays a message if the user selects
                break #exits the program if the user selects option 0