"""
Problem:
In this little assignment you are given a string of space separated numbers,
and have to return the highest and lowest number.

All numbers are valid Int32, no need to validate them.
There will always be at least one number in the input string.
Output string must be two numbers separated by a single space,
and highest number is first.

Examples:
    high_and_low("1 2 3 4 5")   ->  "5 1"
    high_and_low("1 2 -3 4 5")  ->  "5 -3"
    high_and_low("1 9 3 4 -5")  ->  "9 -5"

What I learned:

    - How to split a string into a list of words using the "split()" method.
    - Why iterating over a string character by character breaks numbers like "-3" or "10".
    - How to convert strings to integers with "int()" so that max() and min()
      compare numbers instead of characters.

Source: https://www.codewars.com/kata/554b4ac871d6813a03000035/python

"""

def high_and_low(numbers):
    nums = [int(n) for n in numbers.split()]
    return str(max(nums)) + " " + str(min(nums))
