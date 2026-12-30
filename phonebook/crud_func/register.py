from validations import *

# Create a new dictionary
# assign values to this dict using the respective functions for each of the info
# If a .json file not exists, creates a new list
# Assign the dict created to the .json file list
def register_user():
    contact = {
        "name": name(),
        "category": category(),
        "phone": phone(),
        "email": email(),
    }

    if not FILE.is_file():
        with FILE.open("w", encoding="utf-8") as f:
            json.dump([contact], f, indent=4)
    else:
        with FILE.open("r", encoding="utf-8") as f:
            list = json.load(f)

        list.append(contact)

        with FILE.open("w", encoding="utf-8") as f:
            json.dump(list, f, indent=4, ensure_ascii=False)