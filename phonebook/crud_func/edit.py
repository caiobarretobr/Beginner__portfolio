import json
from pathlib import Path
import questionary
import time
from validations import *

# The user type a name
# The program ensures it's a existing name
# The user chooses for which info to edit
# Type a valid new info for replace
def display_select_edit():

    while True:
        contact = input("Contact name: ")

        if not exists(contact) :
            print(f"The name {contact} doesn't exist in phonebook.")
        else:
            break

    option = questionary.select(
        "SELECT TO EDIT",
        choices = [
            "name",
            "category",
            "phone",
            "email"
        ]
    ).ask()

    if apply_editing(contact, option):
        print("Editing succesfuly made!")
    else:
        print("Editing not succesfull.")

    return

# Receives the name of the contact to edit and the info type for replacing
# Calls one of the validations.py functions for attributing the new information
# Atributes this new info for the respective old info for the choosen name and re-upload it to the phoebook.json
def apply_editing(contact, option):
    with FILE.open("r", encoding="utf-8") as f:
        list = json.load(f)

    match option:
        case "name":
            new = name()
        case "category":
            new = category()
        case "phone":
            new = phone()
        case "email":
            new = email()

    for i in list:
        if i["name"] == contact:
            i[option] = new    

    try:
        with FILE.open("w", encoding="utf-8") as f:
            json.dump(list, f, indent=4, ensure_ascii=False)
        
        return True
    except TypeError as e:
        return False