"""
Problem:
You are going to be given a non-empty string. Your job is to return the
middle character(s) of the string.

    - If the string's length is odd, return the middle character.
    - If the string's length is even, return the middle 2 characters.

Examples:
    get_middle("test")     ->  "es"
    get_middle("testing")  ->  "t"
    get_middle("middle")   ->  "dd"
    get_middle("A")        ->  "A"

What I learned:

    - How to check if a number is odd or even with the modulo operator "%".
    - How to access a character of a string by its index (s[i]).
    - Indexes start at 0, so for an even length the two middle characters
      are at len(s)/2 - 1 and len(s)/2.
    - len(s)/2 returns a float, so it must be converted with int() before
      being used as an index.

Simplified solution:

    def get_middle(s):
        mid = len(s) // 2
        if len(s) % 2 == 0:
            return s[mid - 1:mid + 1]
        return s[mid]

    - "//" is integer division, so int() is no longer needed.
    - Slicing s[mid - 1:mid + 1] gets the two middle characters at once.
    - str() is not needed: a character of a string is already a string.

Source: https://www.codewars.com/kata/56747fd5cb988479af000028/python

"""


def get_middle(s):
    result = ""
    if len(s) % 2 != 0:
        result += str(s[int(len(s) / 2)])
    else:
        result += str(s[int(len(s) / 2) - 1]) + str(s[int(len(s) / 2)])
    return result
