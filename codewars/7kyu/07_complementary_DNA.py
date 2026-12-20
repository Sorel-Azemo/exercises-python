"""
Problem:
Deoxyribonucleic acid (DNA) is a chemical found in the nucleus of cells and
carries the "instructions" for the development and functioning of living
organisms.

In DNA strings, symbols "A" and "T" are complements of each other, as "C"
and "G". Your function receives one side of the DNA (string); you need to
return the other complementary side. DNA strand is never empty or there is
no DNA at all.

Examples:
    DNA_strand("ATTGC")  ->  "TAACG"
    DNA_strand("GTAT")   ->  "CATA"
    DNA_strand("AAAA")   ->  "TTTT"

What I learned:

    - How to build a new string character by character with "+=".
    - How to use if / elif / else to handle several cases in a loop.

Simplified solution:

    pairs = {'A': 'T', 'T': 'A', 'C': 'G', 'G': 'C'}

    def DNA_strand(dna):
        return ''.join([pairs[x] for x in dna])

    - A dictionary stores each letter with its complement, so pairs[x]
      gives the complement of x directly, without any if / elif.
    - The list comprehension [pairs[x] for x in dna] builds the list of
      complements, and ''.join(...) glues them into one string with
      nothing between them.

Source: https://www.codewars.com/kata/554e4a2f232cdd87d9000038/python

"""


def DNA_strand(dna):
    comp_side = ""
    for i in dna:
        if i == "A":
            comp_side += "T"
        elif i == "T":
            comp_side += "A"
        elif i == "C":
            comp_side += "G"
        else:
            comp_side += "C"
    return comp_side
