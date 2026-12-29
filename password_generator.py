import secrets, os, sys

user_command = ""
choose_key = "e"
length = ""
with_digits = False
with_lowercase_letters = False
with_capital_letters = False
with_special_characters = False
with_extended_list_of_special_characters = False
pool = ""
password = ""
passwords = []
quantity_of_passwords = ""

def get_key():
    if os.name == "nt":
        import msvcrt
        return msvcrt.getch().decode("utf-8", errors="ignore")
    else:
        import tty
        import termios
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setcbreak(fd)
            key = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        return key

def ask_options():
    global with_digits, with_lowercase_letters, with_capital_letters, with_special_characters, with_extended_list_of_special_characters
    print("(use -", choose_key, "- to answer)", sep="")
    print("Do you want digits in your password: ")
    with_digits = get_key().lower() == choose_key
    print("Do you want lower case letters in your password: ")
    with_lowercase_letters = get_key().lower() == choose_key
    print("Do you want capital letters in your password: ")
    with_capital_letters = get_key().lower() == choose_key
    print("Do you want special characters in your password: ")
    with_special_characters = get_key().lower() == choose_key
    if with_special_characters:
        print("Do you want extended special characters in your password: ")
        with_extended_list_of_special_characters = get_key().lower() == choose_key

def create_password():
    global pool, password
    if with_digits:
        pool += "0123456789"
    if with_lowercase_letters:
        pool += "abcdefghijklmnopqrstuvwxyz"
    if with_capital_letters:
        pool += "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if with_special_characters:
        pool += "!@#$"
    if with_extended_list_of_special_characters:
        pool += "%^&*()_+-="
    for _ in range(quantity_of_passwords):
        for _ in range(length):
            password += secrets.choice(pool)
        passwords.append(password)
        password = ""

def show_password():
    for i in range(quantity_of_passwords):
        print("\n", i+1, " password: ", passwords[i], sep="", end="")
    print()

def reset_variables():
    global with_digits, with_lowercase_letters, with_capital_letters, with_special_characters, with_extended_list_of_special_characters, pool
    with_digits = False
    with_lowercase_letters = False
    with_capital_letters = False
    with_special_characters = False
    with_extended_list_of_special_characters = False
    pool = ""
    passwords.clear()

while user_command != "q":
    print()
    length = int(input("Enter the length: "))
    while True:
        ask_options()
        if with_digits or with_lowercase_letters or with_capital_letters or with_special_characters or with_extended_list_of_special_characters:
            break
        print("\n" "You didn't choose anything" "\n")
    quantity_of_passwords = int(input("How many passwords do you want: "))
    create_password()
    show_password()
    print("\n" "Press -q- to quit")
    user_command = get_key().lower()
    reset_variables()

print("\n" "Thanks for using the program")
