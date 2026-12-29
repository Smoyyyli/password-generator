# Password Generator

A simple and interactive console application written in Python for generating customizable passwords with instant single-key navigation.

## Features

- **Custom Length & Quantity:** Choose any desired password length and generate multiple passwords in a single run.
- **Flexible Character Sets:** Toggle digits (`0-9`), lowercase letters (`a-z`), uppercase letters (`A-Z`), basic special characters (`!@#$`), and extended special characters (`%^&*()_+-=`).
- **Instant Keypress Navigation:** Select options quickly using single-key presses (`e` to confirm) without needing to press `Enter` after every question.
- **Cross-Platform Support:** Works natively on Linux, macOS, and Windows using built-in terminal modules.
- **Continuous Loop:** Allows generating new batches of passwords in a row until the user presses `q` to quit.

## Requirements

- Python 3.x (uses only built-in libraries: `secrets`, `os`, `sys`, `tty`/`termios`, `msvcrt`)

## How to Run

1. Clone or download this repository.
2. Open your terminal in the project folder.
3. Run the script:
   ```bash
   python3 password_generator.py
   ```
   *(Replace `password_generator.py` with your actual filename if different).*

## Example Output

```text
Enter the length: 12
(use -e- to answer)
Do you want digits in your password: 
Do you want lower case letters in your password: 
Do you want capital letters in your password: 
Do you want special characters in your password: 
Do you want extended special characters in your password: 
How many passwords do you want: 3

1 password: K9#mP2\$vL8@x
2 password: w4!Tz7%qN1^b
3 password: R5&jH3*cX6+p

Press -q- to quit

Thanks for using the program
```
