"""
Problem:
Simple, given a string of words, return the length of the shortest word(s).

The string will never be empty and you do not need to account for
different data types.

Examples:
    find_short("bitcoin take over the world maybe who knows perhaps")  ->  3
    find_short("Let's travel abroad shall we")                         ->  2

What I learned:

    - How to split a sentence into a list of words with "split()".
    - How to use a generator expression inside min():
      min(len(i) for i in words) computes the length of each word and
      keeps the smallest, without building a separate list or a loop.

Source: https://www.codewars.com/kata/57cebe1dc6fdc20c57000ac9/python

"""


def find_short(s):
    new_list = s.split()
    return min(len(i) for i in new_list)
