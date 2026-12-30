# Using strings, conditions and a clean menu.
# Building on Assignment 1, this program introduces user input and conditional statements (if/elif/else) to make the menu interactive.
# It validates the user's menu choice, displays a friendly error message for invalid options, and responds to each valid selection.
# The program continues displaying the menu until the user chooses to exit.

print("Welcome to Budget Tracker by RoboFaith!!") #Welcome message
while True:
 print("Please select one option from the menu below:") #Menu display

 print("1. Add income" )      #option 1
 print("2. Add expense")       #option 2
 print("3. List transactions") #option 3
 print("4. Show summary")      #option 4
 print("0. Exit Menu")         #option 0

 input_choice = input("Enter your choice (0-4):") #request user to input their preferred option from the menu

 if not input_choice.isnumeric():  #ensures that the user inputs a number
    print("Invalid input. Please enter a number between 0 and 4.") #displays an error message if the user inputs a non-numeric value
 else:
  input_choice = int(input_choice) #converts the input to an integer

  if input_choice < 0 or input_choice > 4:
    print("Invalid choice. Please enter a number between 0 and 4.") #displays an error message if the user inputs a number outside the valid range (0-4)

  elif input_choice == 1: 
    print("You selected 'Add income - Coming soon'.") #displays a message if the user selects option 1
  elif input_choice == 2:
    print("You selected 'Add expense - Coming soon'.") #displays a message if the user selects option 2
  elif input_choice == 3:
    print("You selected 'List transactions - Coming soon'.") #displays a message if the user selects option 3
  elif input_choice == 4:
    print("You selected 'Show summary - Coming soon'.") #displays a message if the user selects option 4
  elif input_choice == 0:
    print("Exiting your Budget Tracker by RoboFaith. Goodbye!") #displays a message if the user selects
    break #exits the program if the user selects option 0

  #Your Budget Tracker by RoboFaith continues in the next file (assignment3.py)