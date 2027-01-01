# Import the Path class so painting folders can be accessed through pathlib.
from pathlib import Path

# Build the vault path from main.py's location, not the terminal's current folder.
# This ensures the app finds Pictures Vault even when launched from elsewhere.
VAULT_DIR = Path(__file__).resolve().parent / "Pictures Vault"

# Define the menu choices shown to the user.
options = [
    "1: View Painting List",
    "2: Search Painting",
    "3: Select Painting by Name",
    "4: Quit"
]

# Keep the menu running until the user chooses to quit.
painting_prog = True


def print_box(title, lines):
    """Print text lines inside a border sized to the longest line."""
    # Include the title in the width calculation so it also fits inside the box.
    box_width = max([len(title), *(len(str(line)) for line in lines)])
    border = "+" + "-" * (box_width + 2) + "+"

    # Print the title as the first row, followed by a separator.
    print(f"\n{border}")
    print(f"| {title:<{box_width}} |")
    print(border)

    # Print every line with padding so the right border stays aligned.
    for line in lines:
        print(f"| {str(line):<{box_width}} |")

    # Close the box with the same border used at the top.
    print(border)


def display_painting_info(painting_dir):
    """Print the cleaned information files stored with a painting."""
    # Find every text file inside this painting's folder, including subfolders.
    # Sorting keeps the files in a predictable order each time the app runs.
    info_files = sorted(painting_dir.rglob("*.txt"))

    # Add spacing and a clear heading before printing the painting details.
    print(f"\n{'=' * 60}")
    print(painting_dir.name)
    print("=" * 60)

    # Tell the user when the selected painting has no saved information.
    if not info_files:
        print("No information is available for this painting.")
        return

    # Print each cleaned information file exactly as it is stored in the folder.
    # rstrip removes trailing blank lines without changing the file's formatting.
    for info_file in info_files:
        print(info_file.read_text(encoding="utf-8").rstrip())


def print_paintings():
    # Use the vault path that was built relative to main.py.
    paintings_dir = VAULT_DIR

    # Collect only painting folder names for the list.
    painting_names = [
        painting.name
        for painting in paintings_dir.iterdir()
        if painting.is_dir()
    ]

    # Print the names inside a border instead of displaying their information.
    print_box("Available paintings", painting_names)


def open_painting_choice(painting):
    # Ask whether the user wants to open the selected painting's information.
    choice = input(f"Open information for '{painting.name}'? (y/n): ").strip().casefold()

    # Only display the information when the user confirms with y or yes.
    if choice in {"y", "yes"}:
        display_painting_info(painting)
    else:
        print("Painting information was not opened.")


def select_painting():
    # Use the vault path that was built relative to main.py.
    paintings_dir = VAULT_DIR

    # Ask for a painting name and allow a partial name or cancel back to the menu.
    painting_name = input("Enter a painting name (or 'quit' to cancel): ").strip()

    # Let the user cancel without selecting a painting.
    if painting_name.casefold() in {"quit", "q", "back"}:
        print("Returned to the main menu.")
        return

    # Stop early if the user submits an empty name.
    if not painting_name:
        print("Please enter a painting name.")
        return

    # Convert the input to lowercase so partial-name matching ignores letter casing.
    query = painting_name.casefold()

    # Find folders whose names contain the entered text.
    matches = [
        painting
        for painting in paintings_dir.iterdir()
        if painting.is_dir() and query in painting.name.casefold()
    ]

    # Report whether any painting name matched.
    if not matches:
        print(f"No painting found named '{painting_name}'.")
        return

    # Open immediately when only one painting matches the entered text.
    if len(matches) == 1:
        display_painting_info(matches[0])
        return

    # Show numbered choices inside a box when several paintings match.
    print_box(
        "Multiple paintings matched",
        [f"{index}: {painting.name}" for index, painting in enumerate(matches, start=1)],
    )

    # Read the number corresponding to the desired painting.
    choice = input("Enter the number of the painting (or 'quit' to cancel): ").strip()
    if choice.casefold() in {"quit", "q", "back"}:
        print("Returned to the main menu.")
        return

    # Validate the entered number before using it to select a painting.
    try:
        selected_index = int(choice)
    except ValueError:
        print("Please enter a valid painting number.")
        return

    if selected_index < 1 or selected_index > len(matches):
        print("That painting number is not in the list.")
        return

    # Display the information for the painting selected by number.
    display_painting_info(matches[selected_index - 1])


def search_paintings():
    # Use the vault path that was built relative to main.py.
    search_dir = VAULT_DIR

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
        # Check only folders and compare names without regard to letter casing.
        if painting.is_dir() and query in painting.name.casefold()
    ]

    # Inform the user when no painting folder matches the search.
    if not matches:
        print(f"No paintings found for '{painting_name}'.")
        return

    # Print matching painting names inside a box before asking about each one.
    print_box("Search results", [painting.name for painting in matches])

    # Ask whether to open the information for each matching painting.
    for painting in matches:
        open_painting_choice(painting)


# Display a menu heading and the available options.
def display_options():
    # Reuse the shared box function for consistent CLI formatting.
    print_box("Available options", options)

# Repeat the menu until painting_prog is changed to False.
while painting_prog:
    # Show the options before every menu prompt so they are always visible.
    display_options()

    # Read the user's selected menu option.
    option = input("Enter value of your option: ")

    # Echo the selected option so the user can see their input in the terminal.
    print(option)

    # Run the matching menu action based on the user's choice.
    if option == "1":
        # Display every painting and its saved information.
        print_paintings()
    elif option == "2":
        # Ask the user for a painting name and show matching results.
        search_paintings()
    elif option == "3":
        # Let the user open a painting directly when they know its exact name.
        select_painting()
    elif option == "4":
        # This is a simple placeholder confirmation before exiting.
        print("works")
        # Set the loop condition to False so the menu stops after this iteration.
        painting_prog = False
    else:
        # Keep the menu open and ask for a valid option.
        print("That is not a valid option")
