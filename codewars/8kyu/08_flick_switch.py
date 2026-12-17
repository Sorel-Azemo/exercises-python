"""
Problem:
Create a function that always returns True/true for every item in a given list.
However, if an element is the word 'flick', switch to always returning the opposite boolean value.

Examples
['codewars', 'flick', 'code', 'wars'] ➞ [True, False, False, False]

['flick', 'chocolate', 'adventure', 'sunshine'] ➞ [False, False, False, False]

['bicycle', 'jarmony', 'flick', 'sheep', 'flick'] ➞ [True, True, False, False, True]
Notes
"flick" will always be given in lowercase.
A list may contain multiple flicks.
Switch the boolean value on the same element as the flick itself.

What I learned:
- In Python, bool is a subclass of int (True == 1, False == 0).
  So (1 - state) alternates correctly, and the Codewars tests pass,
  because 0 == False and 1 == True.
- But it returns an int (0/1), not a bool: the output was
  [True, 0, 0, 0] instead of [True, False, False, False].
- The right way to flip a boolean: state = not state
"""

def switch(item):
    result = []
    state = True
    for i in item:
        if i == "flick":
            state = not state
        result.append(state)
    return result

print(switch(['codewars', 'flick', 'code', 'wars']))
# [True, False, False, False]
