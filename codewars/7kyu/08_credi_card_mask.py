"""
Problem:
Usually when you buy something, you're asked whether your credit card number,
phone number or answer to your most secret question is still correct.
However, since someone could look over your shoulder, you don't want that
shown on your screen. Instead, we mask it.

Your task is to write a function maskify, which changes all but the last
four characters into '#'.

Examples:
    maskify("4556364607935616")  ->  "############5616"
    maskify("64607935616")       ->  "#######5616"
    maskify("1")                 ->  "1"
    maskify("")                  ->  ""

What I learned:

    - Slicing with a negative index: cc[-4:] takes the last four characters.
    - Slicing never raises an error when it goes past the limits:
      "1"[-4:] -> "1" and ""[-4:] -> "".
    - Multiplying a string by zero or a negative number gives an empty
      string: "#" * -3 -> "", so short strings need no special case.

Source: https://www.codewars.com/kata/5412509bd436bd33920011bc/python

"""


# return masked string
def maskify(cc):
    return "#" * (len(cc) - 4) + cc[-4:]
