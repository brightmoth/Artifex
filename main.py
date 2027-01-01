# Import the Path class so painting folders can be accessed through pathlib.
from pathlib import Path

# Define the menu choices shown to the user.
options = [
    "1: View Painting List",
    "2: Search Painting",
    "3: Quit"
]

# Keep the menu running until the user chooses to quit.
painting_prog = True

def print_paintings():
    # Use the folder that contains all of the painting folders.
    paintings_dir = Path("Pictures Vault")

    # Check every item in the pictures directory.
    for painting in paintings_dir.iterdir():
        # Only print items that are folders, since each painting has its own folder.
        if painting.is_dir():
            print(painting.name)

def search_paintings():
    # Point to the directory that contains the painting folders.
    search_dir = Path("Pictures Vault")

    # Ask for a painting name and remove extra spaces from the beginning and end.
    painting_name = input("Enter the name of the painting: ").strip()

    # Stop the search early if the user did not enter anything.
    if not painting_name:
        print("Please enter a painting name.")
        return

    # Convert the search text to lowercase so matching ignores letter casing.
    query = painting_name.casefold()

    # Find folders containing the entered text in their names.
    matches = [
        painting
        for painting in search_dir.iterdir()
        if painting.is_dir() and query in painting.name.casefold()
    ]

    # Inform the user when no painting folder matches the search.
    if not matches:
        print(f"No paintings found for '{painting_name}'.")
        return

    # Print a heading followed by each matching painting name.
    print("Results found:")
    for painting in matches:
        print(painting.name)

# Display the available menu options once before accepting commands.
for item in options:
    print(item)
    
# Repeat the menu until painting_prog is changed to False.
while painting_prog == True:
    # Read the user's selected menu option.
    option = input("Enter value of your option: ")
    print(option)

    # Run the matching menu action.
    if option == "1":
        print_paintings()
    elif option == "2":
        search_paintings()
    elif option == "3":
        print("works")
        # Exit the while loop on the next condition check.
        painting_prog = False
    else:
        print("That is not a valid option")
