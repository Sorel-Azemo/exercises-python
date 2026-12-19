
"""
Problem:
Return the number (count) of vowels in the given string.

We will consider a, e, i, o, u as vowels for this Kata (but not y).

The input string will only consist of lower case letters and/or spaces.

Example:
    get_count("monday") ->  2

What I learned:

    - How to check whether a character belongs to another string using the "in" operator.
  
Source: https://www.codewars.com/kata/54ff3102c1bad923760001f3/python

"""

def get_count(sentence):
    count= 0
    vowels = "aeiou"
    for i in sentence:
        if i in vowels:
            count += 1
    return count

