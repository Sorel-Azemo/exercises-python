"""
Problem:
ATM machines allow 4 or 6 digit PIN codes and PIN codes cannot contain
anything but exactly 4 digits or exactly 6 digits.

If the function is passed a valid PIN string, return True, else return False.

Examples:
    validate_pin("1234")   ->  True
    validate_pin("12345")  ->  False
    validate_pin("a234")   ->  False

What I learned:

    - The string method isdigit() returns True when a string contains
      only digits.
    - My first attempt returned False when isdigit() was True: the logic
      was inverted. Reading the condition out loud helps to catch it.
    - How to combine two conditions with "and", and use parentheses
      to group the "or" part: (len(pin) == 4 or len(pin) == 6).

Simplified solution:

    def validate_pin(pin):
        return pin.isdigit() and len(pin) in (4, 6)

    - len(pin) in (4, 6) means "the length is 4 or 6".
    - The whole condition already returns True or False, so no
      if / else is needed.

Source: https://www.codewars.com/kata/55f8a9c06c018a0d6e000132/python

"""


def validate_pin(pin):
    if pin.isdigit() and (len(pin) == 4 or len(pin) == 6):
        return True
    else:
        return False
