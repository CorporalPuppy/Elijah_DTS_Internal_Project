net_worth = 0
bank_balance = 0
current_day = 0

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


def buy_real_estates():
    pass


def sell_real_estates():
    pass


# MAIN
game_over = False
while not game_over:
    print(f"DAY {current_day}")
    print("What do you want to do?")
    print("1. Buy Real Estates")
    print("2. Sell Real Estates")
    print("3. Conserve Money")
    choice_of_the_day = get_valid_int_input(3)
    if choice_of_the_day == 1:
        buy_real_estates()
    elif choice_of_the_day == 2:
        sell_real_estates()
    elif choice_of_the_day == 3:
        pass
    else:
        print("Cannot understand user input")

    current_day += 1
