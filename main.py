# Imports
from pathlib import Path

# Variables

options = [
    "1: View Painting List",
    "2: Search Painting",
    "3: Quit"
]

painting_prog = True

def print_paintings():
    paintings_dir = Path("Pictures Vault")

    # List all (paintings)
    for painting in paintings_dir.iterdir():
        if painting.is_dir():
            print(painting.name)

def search_painting():
    search_dir = Path("Pictures Vault")

    # List all (paintings) // will save and compare to user input for name, currently will be based on exact spelling
    for painting in search_dir.iterdir():
        if painting.is_dir():
            print("Results found: ")
    
    painting_name = input("Enter the name of the painting: ")

# Code

for item in options:
    print(item)
    
while painting_prog == True:
    option = input("Enter value of your option: ")
    print(option)

    if option == "1":
        print_paintings()
    elif option == "2":
        search_painting()
    elif option == "3":
        print("works")
        painting_prog = False
    else:
        print("That is not a valid option")
