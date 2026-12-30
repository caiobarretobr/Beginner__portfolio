import json
from pathlib import Path
import questionary
from validations import *

# Displays the options for the user to choose
# Displays the results done by the filtered_search function
def display_search():

    option = questionary.select(
            "CHOOSE YOUR SEARCH OPTION",
            choices = [
                "Search by category",
                "Search by name"
            ]
        ).ask()

    if option == "Search by category":
        option = questionary.select(
            "SELECT A CATEGORY",
            choices=[
                "Family",
                "Friends",
                "Job",
                "Clients",
                "Others"
            ]
        ).ask()
    else:
        option = input("Type a name: ").strip().lower()

    filtered_list = filtered_search(option)

    if len(filtered_list) == 0:
        print("No results were found\n")
        return
    else:
        print("Found results:")
        for contact in filtered_list:
            for item in contact:
                print(f"{item}: {contact[item]}")
            print("---------------")

# Iterates through the phonebook for discovering if the search is a category or a name
# Creates a list only with the corresponding results according to the type of searching
# Returns the filtered list
def filtered_search(search_option):
    with FILE.open("r", encoding="utf-8") as f:
            list = json.load(f)   

    # Filter by category in alphabetical order
    for dict in list:
        if dict["category"].lower() == search_option.lower():
            filtered_list = sorted(
                [c for c in list if c["category"].lower() == search_option.lower()],
                key=lambda d: d["name"].lower()
            )
            return filtered_list

    # Filter by name in alphabetical order
    filtered_list = [c for c in list if search_option in c["name"].lower()]
    return filtered_list