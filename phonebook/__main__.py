import questionary
from crud_func.register import *
from crud_func.search import *
from crud_func.edit import *
from crud_func.delete import *

def main():
    while True:
        option = questionary.select(
            "CHOOSE AN OPTION",
            choices=[
                "Register user",
                "Search for a user",
                "Edit a user",
                "Delete a user",
                "Exit"
            ]
        ).ask()

        match option:
            case "Register user":
                register_user()
            case "Search for a user":
                display_search()
            case "Edit a user":
                display_select_edit()
            case "Delete a user":
                display_delete()

        if option == "Exit":
            break

if __name__ == "__main__":
    main()