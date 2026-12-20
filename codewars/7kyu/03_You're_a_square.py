"""
Problem:
A square of squares
You like building blocks. You especially like building blocks that are squares. And what you even like more, is to arrange them into a square of square building blocks!

However, sometimes, you can't arrange them into a square. Instead, you end up with an ordinary rectangle! Those blasted things! If you just had a way to know, whether you're currently working in vain… Wait! That's it! You just have to check if your number of building blocks is a perfect square.

Task
Given an integral number, determine if it's a square number:

In mathematics, a square number or perfect square is an integer that is the square of an integer; in other words, it is the product of some integer with itself.

The tests will always use some integral number, so don't worry about that in dynamic typed languages.

Examples
-1  =>  false
 0  =>  true
 3  =>  false
 4  =>  true
25  =>  true
26  =>  false

What I learned:

    - "n ** 0.5" always returns a float (25 ** 0.5 -> 5.0), so checking
      isinstance(..., int) never works.
    - In Python, the square root of a negative number with "** 0.5" returns
      a complex number, so negatives must be handled first.
    - How to use math.isqrt() to get the exact integer square root.
    - "math" is a module from the standard library: no installation needed.
    - A comparison already returns a boolean, so "return a == b" replaces
      an if/else that returns True or False.

Source: https://www.codewars.com/kata/54c27a33fb7da0db0100040e/python

"""

import math


def is_square(n):
    if n < 0:
        return False
    root = math.isqrt(n)
    return root * root == n
