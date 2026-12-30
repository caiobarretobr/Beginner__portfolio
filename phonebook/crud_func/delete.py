import json
from validations import *

# Types a valid name
# Calls the apply_deleting function 
def display_delete():
    while True:
        name = input("Write a valid name: ")

        if not exists(name):
            print("Type an existing contact.")
        else:
            break

    if input("Confirm? (y/n): ").lower() == "y":
        if apply_deleting(name):
            print("Contact succesfully deleted!")
        else:
            print("Deleting not succesfull.")

    else:
        print("Aborting...")

    return

# Receives the contact's name for deleting
# Creates a list comprehension where all the contacts are included except this contact's name
# Returns True if the process was done with no errors
def apply_deleting(name):
    with FILE.open("r", encoding="utf-8") as f:
        list = json.load(f)

    list = [c for c in list if c["name"].lower() != name]

    try:
        with FILE.open("w", encoding="utf-8") as f:
            json.dump(list, f, indent=4, ensure_ascii=False)

        return True
    except TypeError as e:
         return False
