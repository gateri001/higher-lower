#import all requirents
from art import logo, vs
from game_data import data
import random
import os

def clear():
 os.system('cls' if os.name == 'nt' else 'clear')
# create a function that gets the first item
def get_data(data):
    return random.choice(data)
score = 0
end_game = False
a = get_data(data)
while not end_game:
    clear()
    print(logo)
    if score > 0:
        print(f"you are right, current score {score}")
    # get the first item
    name_a = a["name"]
    description_a = a["description"]
    country_a = a["country"]
    follower_count_a = a["follower_count"]


    #  print first item for comparison
    print(f"compare A: {name_a}, a {description_a}, from {country_a}")


    # vs logo
    print(vs)


    b = get_data(data)
    while a == b:
        b=get_data(data)
    name_b = b["name"]
    description_b = b["description"]
    country_b = b["country"]
    follower_count_b = b["follower_count"]
    # print second item for comparison
    print(f"compare B: {name_b}, a {description_b}, from {country_b}")
    # ask the user to pick
    choice = input("who has more followers, Type 'A' or 'B': ")
    # compare using a compare function or something


    if follower_count_a > follower_count_b and choice == "a":
        score += 1
    elif follower_count_b > follower_count_a and choice == "b":
        score += 1
    else:
        end_game = True
        print(f"sorry, thats wrong, your score {score}")
    a = b