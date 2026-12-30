import questionary
import json
from pathlib import Path

# Constant for the path of the list of dictionaries
FILE = Path("phonebook.json")

# Duplicate handling
def exists(name):

    if FILE.is_file():
        with FILE.open("r", encoding="utf-8") as f:
            dados = json.load(f)

        for i in dados:
            if i["name"] == name:
                return True
    else:
        return False

# Displays for the user to type a valid name with minimum 3 chars.
def name():
    while True:
            contact = input("Type a name: ").lower()
    
            if exists(contact):
                print("This contact already exists.")
            elif len(contact) >= 3:
                return contact
            else:
                print("Name must have at least 3 characters.")

# Options for the contact's category displaying for the user to choose
def category():
    contact = questionary.select(
        "Select a category: ",
        choices=[
            "Family",
            "Friends",
            "Job",
            "Clients",
            "Others"
        ]
    ).ask()

    return contact

# Ensures the user type a number with exactly 11 characters 
def phone():
    while True:
        contact = input("Type a phone number: ").lower()
        
        if contact.isdigit and len(contact) == 11:
            return contact
        else:
            print("Type a phone number with 11 characters")

# Ensures that the email the user type has an '@'
def email():
    while True:
        contact = input("Type a Email: ").lower()
        
        if "@" in contact:
            return contact
        else:
            print("Type a valid email with '@'.")