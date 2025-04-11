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
implement a credit score
add credit score when selling land
decrease credit score when due date is not met

THINGS TO DO IMMEDIATELY:
use input() instead of wait

balance loan chances
"""

# LIBRARIES
import random  # Used for random.randrange() function
import time  # Used for time.sleep() function

# VARIABLES
bank_balance = 1000
credit_score = 0
current_day = 0

inbox_notices = {"Overdue Loans": [],
                 }

# format
"""
loan_details = {"Date": current_day,
                "Amount": amount_to_loan,
                "Deadline": countdown_to_deadline
                } 
"""
loaned_amounts = []
owned_lands = []

quit_run = False
game_over = False
goal_reached = False


def get_valid_int_input(max_input_num, locked_range=True):
    """
    This function will deal with all try and excepts errors and int input in general.
    :param locked_range: This is defaulted to True because user will have specified a boundary range.
    :param max_input_num: This will be the maximum inclusive int the user can pick.
    :return: The function will return the valid number inputted by the user.
    """
    found_valid_answer = False
    while not found_valid_answer:
        try:
            input_num = int(input("Answer: "))

            # The following code will run if user HAS specified a boundary range.
            # The following code will check whether the inputted number is within valid ranges set in the parameters
            if locked_range:

                if input_num > max_input_num or input_num <= 0:
                    print(f"Please enter a number from 1 to {max_input_num}.")
                elif 0 < input_num <= max_input_num:
                    found_valid_answer = True
                    return input_num
                else:
                    print(f"Please enter a valid number from 1 to {max_input_num}.")

            # The following code will run if user HAS NOT specified a boundary range.
            # This means that the there is no boundary range specified.
            else:
                return input_num

        except ValueError:
            print("Please enter a number e.g. 1, 2, 3, ... etc.")


def display_intro():
    """
    This function is intended to inform the user on what to do.
    Parameters are not included in this function.
    :return: Does not return any significant values or data.
    """
    print("*" * 50)
    print("Welcome to 'Road to Riches' wherein we simulate YOUR road to riches.")
    print("Here are the details")
    print("GOAL: Reach $1 Trillion before Elon Musk does (100 days)")
    print("You must buy and sell real estates wisely to earn more money each day.")
    print("You only have 1 move per day which will limit the things you can do.")
    print("Notes:")
    print("Loans will be automatically refunded using your bank balance")
    print("Overdue Loans are automatically deducted from your bank balance")
    print("You also cannot be more than $5,000,000 in debt.")
    print("Good Luck!!!")
    generate_wait_time(20, True)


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
    This function is designed to ask the user on which land he would like to buy and deal with the math afterward.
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
    print("4. Return")

    # The following code will handle user choice on what land he would like to buy.
    # The following will then displays the user's transaction.
    land_purchase_choice = get_valid_int_input(4)
    if land_purchase_choice == 1:
        land_purchase_choice = generated_lands[0]
        print(f'You have chosen {land_purchase_choice["Name"]} valued at ${land_purchase_choice["Value"]:,}.')
    elif land_purchase_choice == 2:
        land_purchase_choice = generated_lands[1]
        print(f'You have chosen {land_purchase_choice["Name"]} valued at ${land_purchase_choice["Value"]:,}.')
    elif land_purchase_choice == 3:
        land_purchase_choice = generated_lands[2]
        print(f'You have chosen {land_purchase_choice["Name"]} valued at ${land_purchase_choice["Value"]:,}.')
    elif land_purchase_choice == 4:
        return
    else:
        print("Logic Error in the System")
        return

    # The following code will handle the Bank Balance Math after purchase and the update of owned lands by the user.
    bank_balance = bank_balance - land_purchase_choice['Value']
    print(f"You only have ${bank_balance:,} left after the purchase")
    owned_lands.append(land_purchase_choice)
    generate_wait_time(10, True)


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
        print(f"{len(owned_lands) + 1}. Return")  # Option to return to main menu

        # The following will ask the user for which land to sell and handle the bank_balance math afterward.
        land_to_sell = get_valid_int_input(len(owned_lands) + 1)

        # This will check if the choice was to return and deal with it accordingly
        if land_to_sell == len(owned_lands) + 1:
            return

        for num, land in enumerate(owned_lands):
            if land_to_sell == num + 1:
                # Delete land from the owned_lands list based on the user selling choice
                print(f"Sold {land['Name']} to a prestigious investor!! for ${land['Value']:,}")
                bank_balance = bank_balance + land['Value']
                print(f"Current Bank Balance: ${bank_balance:,}")
                owned_lands.pop(num)

    else:  # Otherwise display a notice containing the user having no rights to any land.
        print("You do not currently own any Real Estate to sell")
    generate_wait_time(10, True)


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
    generate_wait_time(10, True)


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
    """
    This function is designed to simulate a bank loan application based on chances. (specifics may be subject to change)
    Parameters are not included in this function.
    :return: This function does not return any significant data or value to the main line.
    """
    global bank_balance

    print("*" * 50)
    print("How large of a sum would you like to apply for?")
    amount_to_loan = get_valid_int_input(0, locked_range=False)  # Means there will be no limit to the error detection.

    print("BANK LOAN APPLICATION RESULTS")
    chance_of_success = random.randrange(1, 101)

    # The following will run if user amount is WITHIN COLL Bank's acceptable range
    if amount_to_loan <= bank_balance * 100:
        if chance_of_success >= 10:
            loan_details = {"Date": current_day,  # This is the game day during the application
                            "Amount": amount_to_loan,
                            "Deadline": random.randrange(10, 50)}  # This is in game days.

            print(f"Your application of ${amount_to_loan:,} for a LOAN has been ......")
            print("Successfully approved by our wonderful staff!!!")
            print(f'The Deadline for the Loaned Amount is in {loan_details["Deadline"]} Days')

            loaned_amounts.append(loan_details)
            bank_balance = bank_balance + amount_to_loan

        else:
            print("The COLL Bank has DENIED your application to receive a bank loan. This may be because ...")
            print(f"you do not have stability for us to TRUST you with ${amount_to_loan:,}.")
            print("We thank you for your patience!")

    # The following will run if user amount is OUTSIDE COLL Bank's acceptable range
    else:
        print("The COLL Bank has denied your application to receive a bank loan. This may be because ...")
        print(f"The applied amount is larger than the amount in your ACCOUNT to HANDLE and RETURN to us.")
        print("We thank you for your patience!")
    generate_wait_time(10, True)


def display_loans():
    """
    This function is designed to display all the loans of the user and its corresponding information.
    Parameters are not included in this function.
    :return: This function does return any significant values/data.
    """
    print("*" * 50)
    print("*" * 50)
    if loaned_amounts:
        unpack_display_loans(loaned_amounts)
    else:
        print("You do not currently have any Loan")
    generate_wait_time(10, True)


def generate_wait_time(maximum_wait_time, press_to_continue=False):
    """
    This function is designed to add a wait time for the user to process the information displayed before moving on.
    :param press_to_continue: False if we want to generate a wait time otherwise True if we just want a press_to_continue.
    :param maximum_wait_time: Contains the length of time the dev wants to wait before moving onto the next page.
    :return: This function does not return any value or data.
    """
    if not press_to_continue:
        random_time = random.randrange(round(maximum_wait_time / 2), maximum_wait_time + 1)
        for i in range(random_time):
            print(".", end=' ')
            time.sleep(1)
        print()
    else:
        input('Press ENTER to continue...')


def update_loans():
    """
    This function is designed to update all the loans due dates every day and will manage what will happen.
    Parameters are not included in this function.
    :return: This function does not return any significant data or value to the main line.
    """
    global bank_balance

    if loaned_amounts:
        # update every single loan deadlines to minus the date every day
        for loan in loaned_amounts:
            for keys, values in loan.items():
                if keys == "Deadline":
                    loan['Deadline'] = loan['Deadline'] - 1

        # Check CURRENT loans for any overdue amounts:
        # will not run if there are no ongoing loans.
        overdue_loans = []  # contains the loans that are overdue
        for loan in loaned_amounts:
            for keys, values in loan.items():
                if keys == "Deadline" and values <= 0:
                    overdue_loans.append(loan)

        # store the date of application for all overdue loans that are INSIDE the inbox
        overdue_loans_date = []
        for mail_type, data in inbox_notices.items():
            if mail_type == "Overdue Loans":

                # If there are items inside the MAIL
                if data:
                    for loan in data:
                        for keys, values in loan.items():
                            if keys == "Date":
                                overdue_loans_date.append(values)

        # Check if the overdue amount is already in the mailbox
        # only runs if there is an overdue loan in the overdue_loans list
        for loan in overdue_loans:
            # There is SOMETHING in the MAILBOX
            if overdue_loans_date:
                for keys, values in loan.items():
                    # runs if the key,value is on date section of the dictionary
                    if keys == "Date":
                        already_in_mail = False

                        # THERE IS a due loan and searching
                        for days in overdue_loans_date:
                            if values == days:
                                already_in_mail = True  # found a matching loan inside the MAILBOX

                        # THERE IS a due loan but not found in MAIL
                        if not already_in_mail:
                            inbox_notices['Overdue Loans'].append(loan)

            # There is NOTHING in the mailbox
            else:
                inbox_notices['Overdue Loans'].append(loan)

        # Checks if loans in either loaned_amounts or mailbox is -10 days due
        # Automatically deduct loan
        if inbox_notices['Overdue Loans']:
            remove_deduct_loans(inbox_notices['Overdue Loans'], bank_deduct=True)
            remove_deduct_loans(loaned_amounts)


def unpack_display_loans(list_of_loans):
    for num, loan in enumerate(list_of_loans):
        print("*" * 50)
        print(f"DUE LOAN {num + 1}")

        for key, values in loan.items():
            if key == "Date":
                print(f"{key} :\tDay {values}")
            if key == "Amount":
                print(f"{key} :\t${values:,}")
            elif key == "Deadline":
                print(f"{key} :\t{values} Days Left")


def remove_deduct_loans(loan_dict, bank_deduct=False):
    """
    This function is intended to check if the loans in both mail and loaned_amounts have reached the due date and
        act accordingly.
    :param loan_dict: contains the 2D List (List of Dictionaries) where we check for due loans.
    :param bank_deduct: false if the checked amount will not deduct to bank
    :return: This function does not return any significant values or data.
    """
    global bank_balance

    to_remove = []
    for num, loan in enumerate(loan_dict):
        for keys, values in loan.items():
            if keys == "Deadline" and values < -10:
                if bank_deduct:
                    bank_balance -= loan_dict[num]['Amount']
                to_remove.append(loan)
    for items in to_remove:
        loan_dict.remove(items)


def display_game_over():
    """
    This function is intended to mock and laugh at the user rage-quit (jk don't NA me)
    Parameters are not included in this function.
    :return: Does not return any significant value or data.
    """
    print("*" * 50)
    print("What?!?!? You couldn't beat Elon Musk to $1 Trillion???")
    print("Man you suck ... You know")
    print("Life never gives out second chances for free soo...")
    print("Why should I? When my entire purpose here is to see you writhe in despair")
    generate_wait_time(5)
    print("****** GAME OVER ******")
    quit()


def display_game_completed():
    print("*" * 50)
    print("WOW!! You actually beat Elon Musk to $1 Trillion before day 100!?!?!?")
    print("You have my humblest respect!!!")
    print("Thank you for playing this game")
    quit()


def display_misc_menu():
    """
    This function is used when the user wants to open the settings or misc settings.
    This handles what happens when the user wants to restart or quit the game.
    :return:
    """
    global quit_run

    print("*" * 50)
    print("How can we help you?")
    print("1. RESTART RUN")
    print("2. QUIT GAME")
    print("3. RETURN")
    misc_input = get_valid_int_input(3)

    if misc_input == 1:
        quit_run = True
    elif misc_input == 2:
        quit()
    else:
        pass

    generate_wait_time(4)


def reset_run():
    """
    THis function is going to be used to reset all the variables and game data for a new user.
    :return:
    """
    global bank_balance
    global credit_score
    global current_day

    global inbox_notices

    global loaned_amounts
    global owned_lands

    global quit_run
    global game_over
    global goal_reached

    bank_balance = 1000
    credit_score = 0
    current_day = 0

    inbox_notices = {"Overdue Loans": [],
                     }

    loaned_amounts = []
    owned_lands = []

    quit_run = False
    game_over = False
    goal_reached = False


def main():
    """
    This function is the main logic and everyday user choice handler input.
    Parameters are not included in this function.
    :return: This does not return any significant values or data.
    """
    global current_day
    global goal_reached
    global game_over

    while not game_over and not goal_reached and not quit_run:

        # Checks if user has reached the goal or failed the goal or has reached a suffering debt
        if current_day >= 100 and bank_balance < 1000000000000:
            game_over = True
        elif current_day >= 100 and bank_balance >= 1000000000000:
            goal_reached = True
        elif current_day <= 100 and bank_balance >= 1000000000000:
            goal_reached = True
        if bank_balance < -5000000:
            game_over = True

        print("*" * 50)
        print("*" * 50)

        # Prints out all the option the user can pick from
        print(f"DAY {current_day}")
        print(f"Bank Balance: ${bank_balance:,}")
        print()
        print("What do you want to do?")
        print("Real Estates:")
        print("1. Conserve Money")
        print("2. Buy Real Estates")
        print("3. Sell Real Estates")
        print("4. View Owned Real Estates")

        print("Loans:")
        print("5. Apply for a Bank Loan")
        print("6. View Loans")

        print("Misc:")
        print("7. MAIN MENU")

        # Display Inbox Notices if there are any
        if inbox_notices['Overdue Loans']:
            print("*" * 50)
            print("INBOX NOTICE!!!! Loan DUE")
            unpack_display_loans(inbox_notices['Overdue Loans'])
            print("*" * 50)

        # Handle what happens to each path
        choice_of_the_day = get_valid_int_input(7)
        if choice_of_the_day == 1:
            pass
        elif choice_of_the_day == 2:
            buy_real_estates()
        elif choice_of_the_day == 3:
            sell_real_estates()
        elif choice_of_the_day == 4:
            display_owned_real_estates()
        elif choice_of_the_day == 5:
            bank_loan_application()
        elif choice_of_the_day == 6:
            display_loans()
        elif choice_of_the_day == 7:
            display_misc_menu()
        else:
            print("Cannot understand user input")

        # incrementing values and variables
        update_loans()
        update_land_values()
        current_day += 1

        print("Its already the next day?")
        generate_wait_time(10, True)

    # The following will handle all the END/FINAL results to the game.
    if game_over:
        display_game_over()
    elif goal_reached:
        display_game_completed()


# MAIN
sun_rises_on_the_west = False
while not sun_rises_on_the_west:
    for i in range(10):
        print('\n')

    reset_run()
    display_intro()
    main()
