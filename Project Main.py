# LIBRARIES
import random
import time

# VARIABLES

# This will contain the player status window which will hold all the player in depth stats.
player_status_info = {"Name": "",
                      "Health": 100,
                      "Active Skills": {},
                      "Passive Skills": {},
                      "Alias": ""  # This can also mean as nicknames or epitaph
                      }

# This will contain all the possible beginner classes that the player can choose from at the start.
index_of_classes = [{"Name": "Mage",
                     "Health": 70,
                     "Active Skills": {"Fireball": {"Damage": 40,
                                                    "Health": 0
                                                    },
                                       "Magic Missile": {"Damage": 10,
                                                         "Health": 0
                                                         }
                                       },
                     "Passive Skills": {"Mana Vacumm": {"Damage": 0,
                                                        "Health": +10}
                                        },
                     "Descriptions": ""
                     },
                    {"Name": "Warrior",
                     "Health": 100,
                     "Active Skills": {},
                     "Passive Skills": {},
                     "Descriptions": ""
                     },
                    {"Name": "Paladin",
                     "Health": 110,
                     "Active Skills": {},
                     "Passive Skills": {},
                     "Descriptions": ""
                     },
                    {"Name": "Blood Mage",
                     "Health": 30,
                     "Active Skills": {},
                     "Passive Skills": {},
                     "Descriptions": ""
                     }
                    ]

# This will contain the index/list and information of monsters inside the game.
index_of_monsters = [{"Name": "Goblin",
                      "Health": 50,
                      "Attacks": {},
                      "Description": "Short creatures with green fur, horns, pointy ears and cat-like eyes who assume "
                                     "human form to trick humans"
                      },
                     {"Name": "Trolls",
                      "Health": 100,
                      "Attacks": {},
                      "Description": "Beings described as trolls dwell in isolated areas of rocks, mountains, "
                                     "or caves, live together in small family units, and are rarely helpful to human "
                                     "beings."
                      },
                     {"Name": "",
                      "Health": int,
                      "Attacks": {},
                      "Description": ""
                      },
                     {"Name": "",
                      "Health": int,
                      "Attacks": {},
                      "Description": ""
                      }
                     ]

# This will contain an index/list and information of the current obtainable items in the game.
index_of_items = [{"Name": "Banana",
                   "Health": +10
                   },
                  {"Name": "Coconut",
                   "Health": +10
                   },
                  {"Name": "Mana Crystal",
                   "Health": +20
                   },
                  {"Name": "Cursed Item",
                   "Health": -10
                   }
                  ]

# This will contain the items inside the player's inventory.
player_inventory = []


# FUNCTIONS
def get_valid_int_input(max_input_num):
    """
    This function will deal with all try and excepts errors and int input in general.
    :param max_input_num: This will be the maximum inclusive int the user can pick.
    :return: The function will return the valid number inputted by the user.
    """
    found_valid_answer = False
    while not found_valid_answer:
        try:
            input_num = int(input("Answer: "))

            # The following code will check whether the inputted number is within valid ranges set in the parameters.
            if input_num > max_input_num or input_num <= 0:
                print(f"Please enter a number from 1 to {max_input_num}.")
            elif 0 < input_num <= max_input_num:
                found_valid_answer = True
                return input_num
            else:
                print(f"Please enter a valid number from 1 to {max_input_num}.")

        except ValueError:
            print("Please enter a number e.g. 1, 2, 3, ... etc.")


def get_random_event():
    """
    This function is designed to randomly select/chose an event that will occur in the game world.
    Parameters are not needed in this function.
    :return: Returns a string containing the randomly encountered event
    """

    # This is an Array of possible events that can occur in the game world.
    possible_events = ["Combat",
                       "Quests",
                       "World Events",  # Events that affect the entire game world such as an earthquake.
                       "Character Development",  # Events that can level up the player or develop the player skill.
                       "Item Acquisition",  # Events that results in the acquisition of items.
                       "Social Interactions"]  # Interactions between local game world residents.

    return random.choice(possible_events)


def display_player_status_info():
    """
    This function is designed to display the player reuse the same code to display the user status window into one.
    Parameters are not included and required in this function.
    :return: Returns a null/void value and will pass after running
    """
    player_name = player_status_info['Name']
    player_health = player_status_info['Health']
    player_active_skills = player_status_info['Active Skills']
    player_passive_skills = player_status_info['Passive Skills']
    for element, stat in player_status_info.items():
        print(f"{element} {stat}")


# MAIN
user_name = input("What would you like to be called? ")
player_status_info['Name'] = user_name  # Update the status window to the user's inputted name

print(f"Welcome {player_status_info['Name']} to the World After The Fall.")
print("You will now begin your journey across the dream realm and across the world.")
print("You will encounter .... blah blah blah")

print("*" * 50)

print("Select your Starting Class")
for num, game_class in enumerate(index_of_classes):
    print(f"{num + 1} {game_class['Name']}")
selected_class = get_valid_int_input(len(index_of_classes))
player_status_info['Health'] = index_of_classes[selected_class - 1]['Health']
player_status_info['Active Skills'] = index_of_classes[selected_class - 1]['Active Skills']
player_status_info['Passive Skills'] = index_of_classes[selected_class - 1]['Passive Skills']

display_player_status_info()


game_over = False
while not game_over:

    if get_random_event() == "Combat":
        pass
    elif get_random_event() == "Quests":
        pass
    elif get_random_event() == "World Events":
        pass
    elif get_random_event() == "Character Development":
        pass
    elif get_random_event() == "Item Acquisition":
        pass
    elif get_random_event() == "Social Interactions":
        pass
    else:
        print("ERROR 404")
    game_over = True
