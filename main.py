"""
THINGS TO KNOW: (NOTES:)
random.randrange(3,9) -> #returns a number between 3 (included) and 9 (not included)

THINGS YOU MIGHT ADD:
add a decrease land value
add a wait time to help user process information
add bank loans
should add interest on loans
bank seizure land next to a poor man
world economic depression
add a credit score
add a due date for bank loans

CURRENT ISSUES:
balance land prices
balance property increase value
fix the mix-up of year and day.

THINGS TO DO IMMEDIATE:
implement a credit score
add credit score when selling land
decrease credit score when due date is not met
"""

# LIBRARIES
import random

# VARIABLES
net_worth = 0
bank_balance = 1000
credit_score = 0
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


def get_valid_int_input(max_input_num, boundary_error=''):
    """
    This function will deal with all try and excepts errors and int input in general.
    :param boundary_error: This is set to default '' but when specified it will print out said message
    :param max_input_num: This will be the maximum inclusive int the user can pick.
    :return: The function will return the valid number inputted by the user.
    """
    found_valid_answer = False
    while not found_valid_answer:
        try:
            input_num = int(input("Answer: "))

            # The following code will run if the function was called WITH a custom boundary message.
            # The following code will check whether the inputted number is within valid ranges set in the parameters.
            if boundary_error:
                if input_num > max_input_num or input_num <= 0:
                    print(boundary_error)
                elif 0 < input_num <= max_input_num:
                    found_valid_answer = True
                    return input_num
                else:
                    print(boundary_error)

            # The following code will run if the function was called WITHOUT declaring a custom boundary message.
            # The following code will check whether the inputted number is within valid ranges set in the parameters.
            else:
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
    """
    This function is designed to ask the user on which land he would like to buy and deal with the math afterwards.
    Parameters are not included in this function.
    :return: This function does not return anything of value.
    """
    global bank_balance

    print("*" * 50)
    print(f"You have ${bank_balance:,} in your Bank Balance which Estates will you buy?")

    # The following code will generate random lands and print them out as options for the user to pick.
    # This will store all the information inside a list
    generated_lands = []
    for num in range(3):
        generated_land = generate_random_land_values()
        print(f"{num + 1}. {generated_land['Name']} \t Current Value: ${generated_land['Value']:,}")
        generated_lands.append(generated_land)

    # The following code will handle user choice on what land he would like to buy.
    # The following will then displays the user's transaction.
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

    # The following code will handle the Bank Balance Math after purchase and the update of owned lands by the user.
    bank_balance = bank_balance - land_purchase_choice['Value']
    print(f"You only have ${bank_balance:,} left after the purchase")
    owned_lands.append(land_purchase_choice)


def sell_real_estates():
    """
    This function is designed to sell the user's lands from the owned_lands.
    Parameters are not included in this function.
    :return: This function does not return any data when called.
    """
    global bank_balance

    print("*" * 50)
    if owned_lands:  # Used when the user has a land to sell to begin with.

        # The following will display all the user's lands that he/she has rights on.
        print("Which Real Estate would you like to sell?")
        for num, land in enumerate(owned_lands):
            print(f"{num + 1}. {land['Name']}")

        # The following will ask the user for which land to sell and handle the bank_balance math afterwards.
        land_to_sell = get_valid_int_input(len(owned_lands))

        for num, land in enumerate(owned_lands):
            if land_to_sell == num + 1:
                # Delete land from the owned_lands list based on the user selling choice
                print(f"Sold {land['Name']} to a prestigious investor!! for ${land['Value']:,}")
                bank_balance = bank_balance + land['Value']
                print(f"Current Bank Balance: ${bank_balance:,}")
                owned_lands.pop(num)

    else:  # Otherwise display a notice containing the user having no rights to any land.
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


def update_land_values():
    """
    This function is designed to increase the land value of lands per game year based on the percent of increase.
    Parameters are not included in this function.
    :return: THis function does not return any value or data.
    """
    if owned_lands:

        for land in owned_lands:
            percentage = (land['Property Value Rate'] / 100) + 1  # Convert the int in the value dict into a decimal.
            land['Value'] = round(land['Value'] * percentage)
    else:
        return


def bank_loan_application():
    print("*" * 50)
    print("How large of a sum would you like to apply for?")
    amount_to_loan = get_valid_int_input(bank_balance * 10, "Requested amount is outside acceptable range.\n"
                                                            "Enter a another amount less than the inputted amount.")

    print("BANK LOAN APPLICATION RESULTS")
    # generate random bank loan results based on bank balance
    chance_of_success = random.randrange(1, 101)

    if chance_of_success >= 60:
        print("Your application of ")
    else:
        print("The COLL Bank has denied your application to receive a bank loan.")
        print("We thank you for your patience!")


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
    print("5. Apply for a Bank Loan")

    choice_of_the_day = get_valid_int_input(5)
    if choice_of_the_day == 1:  # User wants to buy a real estate.
        buy_real_estates()

    elif choice_of_the_day == 2:  # User wants to sell an owned estate.
        sell_real_estates()

    elif choice_of_the_day == 3:  # User wants to chill all day.
        pass

    elif choice_of_the_day == 4:  # User wants to review all owned land estates
        display_owned_real_estates()

    elif choice_of_the_day == 5:  # User wants to apply for a bank loan.
        bank_loan_application()

    else:
        print("Cannot understand user input")

    update_land_values()
    current_day += 1
