import random
from utils import *

# ============================================================================
# PASSWORD GENERATION FUNCTIONS
# ============================================================================

# STEP 1a: Implement generate_random_password() function
def generate_random_password() -> str:
    """
    Generate a random password with specified characteristics.
    
    Returns:
        str: Generated password
    
    Instructions:
    1. Set a fixed length variable (e.g., length = 12)
    2. Create an empty password string
    3. Calculate remaining_length (start with length)
    4. Build a character pool starting with UPPERCASE + LOWERCASE
    5. Always add at least one number using random.choice(NUMBERS) and add NUMBERS to the pool
    6. Always add at least one symbol using random.choice(SYMBOLS) and add SYMBOLS to the pool
    7. Decrement remaining_length for each character added
    8. Fill the rest of the password randomly from the character pool using a for loop
    9. Use shuffle_string() from utils.py to shuffle the password
    10. Return the shuffled password
    """
    pass  # TODO: Implement this function


# STEP 3a: Implement generate_pin() function
def generate_pin() -> str:
    """
    Generate a PIN code (numbers only).
    
    Returns:
        str: Generated PIN
    
    Instructions:
    1. Set a fixed length variable (e.g., length = 4)
    2. Create an empty pin string
    3. Use a for loop to add random numbers from NUMBERS character set
    4. Return the PIN
    """
    pass  # TODO: Implement this function


# STEP 4a: Implement generate_memorable_password() function
def generate_memorable_password() -> str:
    """
    Generate a memorable password using words from the word list.
    
    Returns:
        str: Generated memorable password
    
    Instructions:
    1. Set fixed values: num_words = 4, separator = "-", capitalize = False
    2. Create an empty password string
    3. Use a for loop to iterate num_words times
    4. For each iteration:
       - Select a random word from WORD_LIST using random.choice()
       - If capitalize is True, use .capitalize() on the word
       - If it's the first word (i == 0), add it directly to password
       - Otherwise, add separator + word to password
    5. Return the password
    """
    pass  # TODO: Implement this function


# ============================================================================
# MENU AND DISPLAY FUNCTIONS
# ============================================================================

# Pre-implemented: display_main_menu() function (provided to students)
def display_main_menu():
    """Display the main menu options."""
    print("\n" + "="*60)
    print("WELCOME TO THE PASSWORD GENERATOR")
    print("="*60)
    print("1. Generate Password")
    print("2. Exit")
    print("="*60)


# Pre-implemented: display_password_type_menu() function (provided to students)
def display_password_type_menu():
    """Display password type selection menu."""
    print("\n" + "="*60)
    print("SELECT PASSWORD TYPE")
    print("="*60)
    print("1. Random Password")
    print("2. PIN Code")
    print("3. Memorable Password")
    print("4. Return to Main Menu")
    print("="*60)


# Pre-implemented: display_separator_menu() function (provided to students)
def display_separator_menu():
    """Display separator selection menu for memorable passwords."""
    print("\n" + "="*60)
    print("SELECT SEPARATOR")
    print("="*60)
    print("1. Hyphens (-)")
    print("2. Spaces ( )")
    print("3. Periods (.)")
    print("4. Commas (,)")
    print("5. Underscores (_)")
    print("="*60)


# Pre-implemented: display_password() function (provided to students)
def display_password(password: str, password_num: int = 0, is_multiple: bool = False):
    """
    Display a single generated password with strength score.
    
    Args:
        password (str): The password to display
        password_num (int): Password number (if displaying multiple, 0 means single password)
        is_multiple (bool): Whether displaying multiple passwords
    """
    strength = calculate_strength(password)
    
    if is_multiple:
        print(f"Password {password_num}: {password}")
        print(f"Strength: {strength}\n")
    else:
        print(f"Password: {password}")
        print(f"Strength: {strength}")


# ============================================================================
# PASSWORD GENERATION WORKFLOWS
# ============================================================================

# STEP 1b: Implement generate_random_password_workflow() function
def generate_random_password_workflow():
    """
    Handle the random password generation workflow.
    
    Instructions:
    1. Print a header with "RANDOM PASSWORD GENERATION" and separator lines
    2. Get the number of passwords to generate using validate_choice() (range 1-5)
    3. Print a header with "GENERATED PASSWORDS" and separator lines
    4. See STEP 1c for the generation loop
    5. Print separator line
    6. Use input() to wait for user to press Enter before returning
    """
    pass  # TODO: Implement this function


# STEP 1c: Generate and display multiple passwords (1-5)
# This step is part of generate_random_password_workflow()
# Instructions:
# 1. Set is_multiple = True if num_passwords > 1, otherwise False
# 2. Use a for loop to iterate num_passwords times
# 3. Inside the loop:
#    - Call generate_random_password() and store result
#    - Call display_password() with the password, password_num=(i + 1), and is_multiple
# Note: Add this code inside the generate_random_password_workflow() function


# STEP 3b: Implement generate_pin_workflow() function
def generate_pin_workflow():
    """
    Handle the PIN generation workflow.
    
    Instructions:
    1. Print a header with "PIN CODE GENERATION" and separator lines
    2. Get the number of PINs to generate using validate_choice() (range 1-5)
    3. Print a header with "GENERATED PASSWORDS" and separator lines
    4. See STEP 3c for the generation loop
    5. Print separator line
    6. Use input() to wait for user to press Enter before returning
    """
    pass  # TODO: Implement this function


# STEP 3c: Generate and display multiple PINs (1-5)
# This step is part of generate_pin_workflow()
# Instructions:
# 1. Set is_multiple = True if num_pins > 1, otherwise False
# 2. Use a for loop to iterate num_pins times
# 3. Inside the loop:
#    - Call generate_pin() and store result
#    - Call display_password() with the pin, password_num=(i + 1), and is_multiple
# Note: Add this code inside the generate_pin_workflow() function


# STEP 4b: Implement generate_memorable_password_workflow() function
def generate_memorable_password_workflow():
    """
    Handle the memorable password generation workflow.
    
    Instructions:
    1. Print a header with "MEMORABLE PASSWORD GENERATION" and separator lines
    2. Get the number of passwords to generate using validate_choice() (range 1-5)
    3. Print a header with "GENERATED PASSWORDS" and separator lines
    4. See STEP 4c for the generation loop
    5. Print separator line
    6. Use input() to wait for user to press Enter before returning
    """
    pass  # TODO: Implement this function


# STEP 4c: Generate and display multiple passwords (1-5)
# This step is part of generate_memorable_password_workflow()
# Instructions:
# 1. Set is_multiple = True if num_passwords > 1, otherwise False
# 2. Use a for loop to iterate num_passwords times
# 3. Inside the loop:
#    - Call generate_memorable_password() and store result
#    - Call display_password() with the password, password_num=(i + 1), and is_multiple
# Note: Add this code inside the generate_memorable_password_workflow() function


# STEP 2b: Implement generate_password() function (password type selection menu)
def generate_password():
    """
    Main password generation menu and workflow.
    
    Instructions:
    1. Create a while True loop
    2. Inside the loop:
       - Call display_password_type_menu()
       - Get user choice using validate_choice() (range 1-4)
       - Use if/elif/else to handle choices:
         * Choice 1: Call generate_random_password_workflow()
         * Choice 2: Call generate_pin_workflow()
         * Choice 3: Call generate_memorable_password_workflow()
         * Choice 4: break to exit the loop
    """
    pass  # TODO: Implement this function


# ============================================================================
# MAIN PROGRAM
# ============================================================================

# STEP 2a: Implement main() function (main program loop)
def main():
    """
    Main program loop.
    
    Instructions:
    1. Create a while True loop
    2. Inside the loop:
       - Call display_main_menu()
       - Get user choice using validate_choice() (range 1-2)
       - Use if/elif to handle choices:
         * Choice 1: Call generate_password()
         * Choice 2: Print goodbye message and break
    """
    pass  # TODO: Implement this function


if __name__ == "__main__":
    main()

