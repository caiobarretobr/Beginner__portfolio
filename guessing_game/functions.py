import random
import re
import questionary
import json
from pathlib import Path
import os
from itertools import pairwise
import sys

# If the user exists, the punctuation of the current user gets attributed by the punctuation registred in players.json, if not, the points starts with 0 until a first game winning
# When a user wins and the user already exists, the program don't need to access everytime the players.json for checking if its a record, just access the object and make a simple comparison
class User():
    def __init__(self):
        self.username = None
        self.points = 0

CURRENT_USER = User()
FILE = Path("players.json")

# Displays for the user to choose wether to login/signup or exit
# Ensures the user would type a more than 3 characters username
# Returns True if the user choose login/signup
def display_login():
    option = questionary.select(
        "Guessing game:",
        choices=[
            "Enter/Create user",
            "Exit"
        ],
    ).ask()

    if option == "Enter/Create user":
        while True:
            username = str(input("Type your username: "))

            if len(str(username)) >= 3:
                print(f"This is {username}")
                break
            else:
                print("Username must have at least 3 characters.")


        if connect_user(username) == True:
            print(f"User {username} succesfully logged in.\n")

        else:
            print(f"New user {username}'s account created.\n")

        return True
    else:
        return "Exit"

# Attributes the user's username for the object, updates de user and points if the user already exists
# Returns True if the user already exists
# Returns False if it doesn't
def connect_user(username):

    if FILE.is_file():
        with FILE.open("r", encoding="utf-8") as f:
            users = json.load(f)

        for key, value in users.items():
            if key == username:
                CURRENT_USER.username = username
                CURRENT_USER.points = value

                return True
    
    CURRENT_USER.username = username

    return False

# Asks for the user for Easy, medium, hard mode or exit the game
# Returns a tuple corresponding for random number, number of tries, and how many points the level worth
# Returns false if the user wants to exit the game
def display_game_mode():

    option = questionary.select(
        "Set the game mode: ",
        choices=[
            "Easy",
            "Medium",
            "Hard",
            "Exit game"
        ],
    ).ask()

    match option:
        case "Easy":
            number = random.randint(1, 10)
            tries = 10
            points = 10
        case "Medium":
            number = random.randint(11, 20)
            tries = 5
            points = 30
        case "Hard":
            number = random.randint(21, 30)
            tries = 2
            points = 50
        case "Exit game":
            return "Exit"

    return (number, tries, points)

# Asks the user for a number
# Repeats the asking the number of times according to the game level choosed by the user
# Gives tips for the user. ex: the number is smaller or greater
# If the user wins, returns the number of points he earned, else, return false
def guessing_game(info: tuple):

    for i in range(0, info[1]):
        
        while True:
            answer = input("Which number am i thinking?")

            if answer.isdigit():
                answer = int(answer)
                break
            else:
                print("Type a number!")

        if answer == info[0]:
            print(f"You won! Score:{info[2] - i}\n")

            return info[2] - i
        elif i == info[1]-1:
            print("You lost! Play again.\n")
        else:
            if answer > info[0]:
                print(f"The number is smaller! You have only {info[1]-i-1} tries left.\n")
            if answer < info[0]:
                print(f"The number is greater! There is only {info[1]-i-1} tries left.\n")

    return 0

# Check if the user's punctuation is a record
# If it is, both the user object is updated
def update_user_points(points):
    if points > CURRENT_USER.points:
        CURRENT_USER.points = points

        return True
    else:
        return False

# Create players.json file if not exists
# If the user exists, updates the current user punctuation in .json file if the user did a record
# If the user don't exists, appends a new key value pair in the file for the new user
def update_json():
    player = {
        CURRENT_USER.username: CURRENT_USER.points
    }

    if not FILE.is_file():
        with FILE.open("w", encoding="utf-8") as f:
            json.dump(player, f)

    else:
        with FILE.open("r", encoding="utf-8") as f:
            users = json.load(f)

        users[CURRENT_USER.username] = CURRENT_USER.points
        
        with FILE.open("w", encoding="utf-8") as f:
            json.dump(users, f, indent=4, ensure_ascii=False)


# Receives a list with player's list in decrescent order
# Prints formated text with each one's position
def display_scoreboard(users):
    print("------SCOREBOARD-----")
    
    if users == False:
        print("There's still no players.\n")
    else:
            i = 1            
            for key, value in users.items():

                if value > 0:
                    print(f"{i}. {key}: {value} points.")

                i += 1

            print("")

    print("\n")

# Check if the players.json file exists
# If it exists and there is users in the file, the file's list is attributed into a dict 'users'
# The 'users' dict is ordered in decrescent order with list comprehension
# Uploads the 'users' dict again as an updated list into the p'layers.json' file
# Returns the 'users' dict
# If the file exists but there's no players or the file don't exists, return False
def score_sort():

    if FILE.is_file():
        with open(FILE, "r", encoding="utf-8") as f:
            users = json.load(f)

        if len(users) > 0:
            users = dict(sorted(users.items(), key=lambda item: item[1], reverse=True))
        else:
            return False

        with FILE.open("w", encoding="utf-8") as f:
            json.dump(users, f, indent=4, ensure_ascii=False)

        return users

    return False