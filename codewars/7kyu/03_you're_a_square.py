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
    - int() cuts off the decimal part (int(5.09) -> 5): squaring it again
      and comparing to n tells if the root was exact.
    - In Python, "(-1) ** 0.5" returns a complex number and int() cannot
      convert it, so negatives must be excluded first with "n >= 0 and".
    - "and" stops at the first False value (short-circuit), so the root
      is never computed for negative numbers.
    - A comparison already returns a boolean, so it can be returned directly
      without an if/else.

Source: https://www.codewars.com/kata/54c27a33fb7da0db0100040e/python

"""
def is_square(n):
    return n >= 0 and n == int(n ** 0.5) ** 2
