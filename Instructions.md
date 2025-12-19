# Week 15: Password Generator - Basic Features

## Overview

Welcome to the first week of your Midterm Password Generator project! This week, you'll build a working password generator that can create three different types of passwords: Random Passwords, PIN Codes, and Memorable Passwords. You'll learn to organize code into functions, create menu systems, and generate multiple passwords at once.

## Learning Objectives

- Implement functions to generate different password types
- Create workflow functions that handle user interaction
- Use loops to generate multiple passwords
- Build a menu system with while loops
- Use string operations and random number generation
- Call utility functions provided in `utils.py`

## Project Structure

Your starting project has function stubs and pre-implemented display functions. This week, you'll:

1. **Random Password**: Generate random passwords with letters, numbers, and symbols
2. **Main Program**: Create the main menu loop and password type selection
3. **PIN Code**: Generate numeric PIN codes
4. **Memorable Password**: Generate passwords using words from a word list

## Step-by-Step Instructions

### Step 1: Random Password (Complete Feature - First Working Example)

We'll start by completing the Random Password feature. This gives you a working example to understand the pattern before building the rest of the program.

#### Step 1a: Implement `generate_random_password()` function

This function generates a random password with fixed characteristics (always includes numbers and symbols).

**Approach:**
1. Set up fixed values and initialize variables
2. Add required characters (one number, one symbol) to the password
3. Fill the rest with random characters
4. Shuffle the password to randomize positions

**Hints:**
- Start with `length = 12`, an empty `password` string, and `remaining_length = length`
- Build a `char_pool` starting with `UPPERCASE + LOWERCASE`
- Add one number: use `random.choice(NUMBERS)`, add to `password`, add `NUMBERS` to `char_pool`, decrement `remaining_length`
- Add one symbol: use `random.choice(SYMBOLS)`, add to `password`, add `SYMBOLS` to `char_pool`, decrement `remaining_length`
- Use a `for` loop with `range(remaining_length)` to fill the rest from `char_pool`
- Call `shuffle_string(password)` from `utils.py` to randomize positions, then return it

**Example structure:**
```python
def generate_random_password() -> str:
    length = 12
    password = ""
    remaining_length = length
    char_pool = UPPERCASE + LOWERCASE
    
    # Add required characters (number and symbol)
    # ... your code here ...
    
    # Fill the rest randomly
    # ... your code here ...
    
    # Shuffle and return
    return shuffle_string(password)
```

**Key Concepts:**
- String concatenation: `password += character`
- `random.choice()` to select random characters
- `for` loops with `range()`
- Calling utility functions: `shuffle_string(password)`

#### Step 1b: Implement `generate_random_password_workflow()` function

This function handles the user interaction for generating random passwords.

**Hints:**
- Print a header with "RANDOM PASSWORD GENERATION" and separator lines (use `"="*60`)
- Get the number of passwords to generate using `validate_choice("How many passwords to generate? (1-5): ", 1, 5)`
- Print another header with "GENERATED PASSWORDS" and separator lines
- See Step 1c for the generation loop
- Print a separator line after passwords are displayed
- Use `input("\nPress Enter to return to main menu...")` to wait for user

**Key Concepts:**
- Calling utility functions: `validate_choice()` handles input validation for you
- String repetition: `"="*60` creates a line of 60 equals signs

#### Step 1c: Generate and display multiple passwords (1-5)

This step is part of `generate_random_password_workflow()`. Add this code inside that function.

**Hints:**
- Set `is_multiple = True` if `num_passwords > 1`, otherwise `False`
- Use a `for` loop with `range(num_passwords)` to iterate
- Inside the loop:
  - Call `generate_random_password()` and store the result
  - Call `display_password(password, password_num=(i + 1), is_multiple=is_multiple)`
  - The `password_num` should be `i + 1` (since `i` starts at 0)

**Key Concepts:**
- `for` loops with `range()`
- Function calls and storing return values
- Passing multiple arguments to functions

**Test Step 1:** Run your program and test the Random Password workflow. You should be able to generate 1-5 passwords, and each should display with a strength rating.

---

### Step 2: Main Program Structure (Now You Understand the Pattern)

Now that you've completed one full feature, you understand the pattern. Let's build the main program structure that ties everything together.

#### Step 2a: Implement `main()` function (main program loop)

This is the entry point of your program. It creates the main menu loop.

**Hints:**
- Create a `while True` loop
- Inside the loop:
  - Call `display_main_menu()` to show the menu
  - Get user choice using `validate_choice("Enter your choice (1-2): ", 1, 2)`
  - Use `if/elif` to handle choices:
    - Choice 1: Call `generate_password()`
    - Choice 2: Print a goodbye message (e.g., `"\nThanks for using the Password Generator! Goodbye!"`) and `break` to exit

**Key Concepts:**
- `while True` loops for program flow
- `break` to exit loops
- Conditional logic with `if/elif`

#### Step 2b: Implement `generate_password()` function (password type selection menu)

This function shows the password type menu and routes to the appropriate workflow.

**Hints:**
- Create a `while True` loop
- Inside the loop:
  - Call `display_password_type_menu()` to show options
  - Get user choice using `validate_choice("Enter your choice (1-4): ", 1, 4)`
  - Use `if/elif/else` to handle choices:
    - Choice 1: Call `generate_random_password_workflow()`
    - Choice 2: Call `generate_pin_workflow()` (you'll implement this in Step 3)
    - Choice 3: Call `generate_memorable_password_workflow()` (you'll implement this in Step 4)
    - Choice 4: `break` to return to main menu

**Key Concepts:**
- Nested loops (menu within menu)
- Function calls to workflow functions
- `break` to exit inner loop and return to outer menu

**Test Step 2:** Run your program. You should be able to navigate the main menu and password type menu. Random Password should work, but PIN and Memorable Password will show errors until you implement them in the next steps.

---

### Step 3: PIN Code (Complete Feature)

Now you'll implement the PIN code feature following the same pattern as Random Password.

#### Step 3a: Implement `generate_pin()` function

This function generates a PIN code (numbers only).

**Hints:**
- Set a fixed `length = 4` variable
- Create an empty `pin` string
- Use a `for` loop with `range(length)` to iterate
- Inside the loop, add a random number from `NUMBERS` using `random.choice(NUMBERS)`
- Return the PIN

**Key Concepts:**
- Similar pattern to `generate_random_password()` but simpler (no character pool, no shuffling needed)

#### Step 3b: Implement `generate_pin_workflow()` function

This function handles the user interaction for generating PIN codes.

**Hints:**
- Follow the same pattern as `generate_random_password_workflow()`
- Print a header with "PIN CODE GENERATION" and separator lines
- Get the number of PINs to generate using `validate_choice("How many PINs to generate? (1-5): ", 1, 5)`
- Print a header with "GENERATED PASSWORDS" and separator lines
- See Step 3c for the generation loop
- Print separator line and wait for user input

#### Step 3c: Generate and display multiple PINs (1-5)

This step is part of `generate_pin_workflow()`. Add this code inside that function.

**Hints:**
- Follow the same pattern as Step 1c
- Set `is_multiple = True` if `num_pins > 1`, otherwise `False`
- Use a `for` loop to iterate `num_pins` times
- Inside the loop:
  - Call `generate_pin()` and store the result
  - Call `display_password(pin, password_num=(i + 1), is_multiple=is_multiple)`

**Test Step 3:** Run your program and test PIN generation. You should be able to generate 1-5 PINs, and each should display with a strength rating.

---

### Step 4: Memorable Password (Complete Feature)

Finally, you'll implement the Memorable Password feature, which uses words from a word list.

#### Step 4a: Implement `generate_memorable_password()` function

This function generates a memorable password using words from the word list.

**Hints:**
- Set fixed values: `num_words = 4`, `separator = "-"`, `capitalize = False`
- Create an empty `password` string
- Use a `for` loop with `range(num_words)` to iterate
- Inside the loop:
  - Select a random word from `WORD_LIST` using `random.choice(WORD_LIST)`
  - If `capitalize` is `True`, use `.capitalize()` on the word: `word = word.capitalize()`
  - If it's the first word (`i == 0`), add it directly to `password`
  - Otherwise, add `separator + word` to `password`
- Return the password

**Key Concepts:**
- String methods: `.capitalize()` to capitalize the first letter
- Conditional logic: `if capitalize:` and `if i == 0:`
- String concatenation with separators

#### Step 4b: Implement `generate_memorable_password_workflow()` function

This function handles the user interaction for generating memorable passwords.

**Hints:**
- Follow the same pattern as the other workflow functions
- Print a header with "MEMORABLE PASSWORD GENERATION" and separator lines
- Get the number of passwords to generate using `validate_choice("How many passwords to generate? (1-5): ", 1, 5)`
- Print a header with "GENERATED PASSWORDS" and separator lines
- See Step 4c for the generation loop
- Print separator line and wait for user input

#### Step 4c: Generate and display multiple passwords (1-5)

This step is part of `generate_memorable_password_workflow()`. Add this code inside that function.

**Hints:**
- Follow the same pattern as Steps 1c and 3c
- Set `is_multiple = True` if `num_passwords > 1`, otherwise `False`
- Use a `for` loop to iterate `num_passwords` times
- Inside the loop:
  - Call `generate_memorable_password()` and store the result
  - Call `display_password(password, password_num=(i + 1), is_multiple=is_multiple)`

**Test Step 4:** Run your program and test Memorable Password generation. You should be able to generate 1-5 memorable passwords, and each should display with a strength rating.

---

## Testing Your Program

Once you've completed all steps, test your program thoroughly:

1. **Main Menu**: Navigate through all menus
2. **Random Password**: Generate 1, 3, and 5 passwords - verify they include numbers and symbols
3. **PIN Code**: Generate 1, 3, and 5 PINs - verify they're 4 digits
4. **Memorable Password**: Generate 1, 3, and 5 passwords - verify they use words with hyphens
5. **Menu Navigation**: Test returning to main menu and exiting the program

## Common Issues and Solutions

**Issue:** Program crashes when selecting PIN or Memorable Password
- **Solution:** Make sure you've implemented all workflow functions (Steps 3b and 4b)

**Issue:** Passwords don't include numbers/symbols
- **Solution:** Check that you're adding numbers and symbols before filling the rest in Step 1a

**Issue:** "NameError" when calling functions
- **Solution:** Make sure you've implemented the function before calling it. Check the order of your steps.

**Issue:** Menu doesn't loop correctly
- **Solution:** Verify your `while True` loops have proper `break` statements

## Checklist

Before submitting, verify:

- [ ] Step 1a: `generate_random_password()` generates passwords with numbers and symbols
- [ ] Step 1b: `generate_random_password_workflow()` displays menu and gets user input
- [ ] Step 1c: Can generate 1-5 random passwords
- [ ] Step 2a: `main()` function creates main menu loop
- [ ] Step 2b: `generate_password()` shows password type menu and routes correctly
- [ ] Step 3a: `generate_pin()` generates 4-digit PINs
- [ ] Step 3b: `generate_pin_workflow()` displays menu and gets user input
- [ ] Step 3c: Can generate 1-5 PINs
- [ ] Step 4a: `generate_memorable_password()` generates passwords with words
- [ ] Step 4b: `generate_memorable_password_workflow()` displays menu and gets user input
- [ ] Step 4c: Can generate 1-5 memorable passwords
- [ ] All password types display with strength ratings
- [ ] Can navigate all menus and exit the program
- [ ] No errors when running the program

## Next Steps

Once you've completed Week 15, you'll have a fully functional password generator with three password types. In Week 16, you'll add customization options so users can control password length, character types, and other settings. Great work!

