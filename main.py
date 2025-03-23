"""
THINGS TO KNOW: (NOTES:)
random.randrange(3,9) -> #returns a number between 3 (included) and 9 (not included)

THINGS YOU MIGHT ADD:
add a decrease land value
add a wait time to help user process information

CURRENT ISSUES:

"""

# LIBRARIES
import random

# VARIABLES
net_worth = 0
bank_balance = 1000
current_day = 0

owned_lands = []

available_lands = [{"Name": "100 Valley Road",
                    "Value": 1000,
                    "Property Value Rate": 10
                    },
                   {"Name": "35 Joy Road",
                    "Value": 50,
                    "Property Value Rate": 15
                    }
                   ]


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


def generate_random_land_values():
    """
    This function is design to generate a random land with random property value and increase rate.
    Parameters are not included in this function.
    :return: This Function will return a dictionary/Hash Table of the land information.
    """
    index_of_road_names = ["Happy Valley", "Miles", "Morgan", "Beagle", "Eagle", "Mary", "Wake"]
    random.shuffle(index_of_road_names)
    generated_land = {"Name": f"{random.randrange(1, 101)} {index_of_road_names[0]} Road",
                      "Value": random.randrange(100, 1000000),
                      "Property Value Rate": random.randrange(1, 100)}

    return generated_land


def buy_real_estates():
    print("*" * 50)
    print(f"You have ${bank_balance:,} in your Bank Balance which Estates will you buy?")

    # The following code will generate random lands and print them out as options for the user to pick.
    # This will store all the information inside a list
    generated_lands = []
    for num in range(3):
        generated_land = generate_random_land_values()
        print(f"{num + 1}. {generated_land['Name']} \t Current Value: ${generated_land['Value']:,}")
        generated_lands.append(generated_land)

    # The following code will handle user choice on what land he would like to buy
    land_purchase_choice = get_valid_int_input(3)
    if land_purchase_choice == 1:
        land_purchase_choice = generated_lands[0]
        print(f'You have chosen {land_purchase_choice["Name"]} valued at ${land_purchase_choice["Value"]:,}.')
    elif land_purchase_choice == 2:
        land_purchase_choice = generated_lands[1]
        print(f'You have chosen {land_purchase_choice["Name"]} valued at ${land_purchase_choice["Value"]:,}.')
    elif land_purchase_choice == 3:
        land_purchase_choice = generated_lands[2]
        print(f'You have chosen {land_purchase_choice["Name"]} valued at ${land_purchase_choice["Value"]:,}.')
    else:
        print("Logic Error in the System")
        return

    # Bank Balance Math Aftermath
    after_purchase_balance = bank_balance - land_purchase_choice['Value']
    print(f"You only have ${after_purchase_balance:,} left after the purchase")
    # Append generated land to user inventory
    owned_lands.append(land_purchase_choice)
    return


def sell_real_estates():
    print("*" * 50)
    if owned_lands:

        print("Which Real Estate would you like to sell?")
        for num, land in enumerate(owned_lands):
            print(f"{num + 1}. {land['Name']}")

        land_to_sell = get_valid_int_input(len(owned_lands))
        for num, land in enumerate(owned_lands):
            if land_to_sell == num + 1:
                # Deal with selling math

                owned_lands.pop(owned_lands[num])

        print(owned_lands)
    else:
        print("You do not currently own any Real Estate to sell")


def display_owned_real_estates():
    """
    This function is designed to display all the user owned lands into a readable format.
    Parameters are not included in this function.
    :return: This function will also not return anything when called.
    """
    if owned_lands:  # Checks if the list has anything inside of it.

        for num, land in enumerate(owned_lands):
            print("*" * 50)

            for key, value in land.items():
                if key == "Name":
                    print(f"{key} : \t\t\t\t\t{value}")
                elif key == "Value":
                    print(f"{key} : \t\t\t\t${value:,}")
                elif key == "Property Value Rate":
                    print(f"{key} : \tIncrease of {value}% per anum")

    else:
        print("You currently do not own any Real Estate")


# MAIN
game_over = False
while not game_over:
    print("*" * 50)
    print("*" * 50)
    print(f"DAY {current_day}")
    print("What do you want to do?")
    print("1. Buy Real Estates")
    print("2. Sell Real Estates")
    print("3. Conserve Money")
    print("4. View Owned Real Estates")
    choice_of_the_day = get_valid_int_input(4)
    if choice_of_the_day == 1:
        buy_real_estates()
    elif choice_of_the_day == 2:
        sell_real_estates()
    elif choice_of_the_day == 3:
        pass
    elif choice_of_the_day == 4:
        display_owned_real_estates()
    else:
        print("Cannot understand user input")

    current_day += 1
