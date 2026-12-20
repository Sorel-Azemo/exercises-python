"""
Problem:
Implement a function that adds two numbers together and returns their sum
in binary. The conversion can be done before, or after the addition.

The binary number returned should be a string.

Examples:
    add_binary(1, 1)  ->  "10"    (1 + 1 = 2 in decimal or 10 in binary)
    add_binary(5, 9)  ->  "1110"  (5 + 9 = 14 in decimal or 1110 in binary)

What I learned:

    - How binary works: only the digits 0 and 1, and each position is worth
      double the one to its right (1, 2, 4, 8...).
      "1110" = 0*1 + 1*2 + 1*4 + 1*8 = 14.
    - The built-in bin() function converts a number to a binary string,
      with a "0b" prefix: bin(14) -> "0b1110".
    - Slicing with [2:] removes the first two characters ("0b").
    - Doing the addition first, then the conversion, is the simplest way.

Simplified solution:

    def add_binary(a, b):
        return format(a + b, "b")

    - format(n, "b") converts directly to binary without the "0b" prefix,
      so no slicing is needed.

Source: https://www.codewars.com/kata/551f37452ff852b7bd000139/python

"""


def add_binary(a, b):
    return bin(a + b)[2:]
