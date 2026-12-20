"""
Problem:
This time no story, no theory. The examples below show you how to write
function accum.

The parameter of accum is a string which includes only letters from
a..z and A..Z.

Examples:
    accum("abcd")     ->  "A-Bb-Ccc-Dddd"
    accum("RqaEzty")  ->  "R-Qq-Aaa-Eeee-Zzzzz-Tttttt-Yyyyyyy"
    accum("cwAt")     ->  "C-Ww-Aaa-Tttt"

What I learned:

    - How to use upper() and lower() to change the case of a letter.
    - A string can be repeated with "*": "a" * 3 -> "aaa".
    

Simplified solution:

    def accum(st):
        return "-".join(c.upper() + c.lower() * i for i, c in enumerate(st))

    - enumerate(st) gives both the index and the letter at each step,
      so no manual counter is needed.
    - "-".join(...) puts a dash only between the parts, never at the end,
      so there is no need to handle the last letter separately.

Source: https://www.codewars.com/kata/5667e8f4e3f572a8f2000039/python

"""


def accum(st):
    rank = 0
    new_list = ""
    for i in st:
        if rank != len(st) - 1:
            new_list += i.upper() + i.lower() * rank + "-"
        else:
            new_list += i.upper() + i.lower() * rank
        rank += 1
    return new_list
