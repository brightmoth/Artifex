# Imports

# Variables

options = [
    "1: View Painting List",
    "2: Search Painting",
    "3: Quit"
]

painting_prog = True



# Code

for item in options:
    print(item)
    
while painting_prog == True:
    option = input("Enter value of your option: ")
    print(option)

    if option == "1":
        print("works")
    elif option == "2":
        print("works")
    elif option == "3":
        print("works")
        painting_prog = False
    else:
        print("That is not a valid option")
