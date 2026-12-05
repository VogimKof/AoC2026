from collections import deque

def min_instructions(line):

    #if line has only one distinct letter then return 1
    #otherwise we searh for pattern, worst scenario is that pattern is entire string 
    letters = "roygbv"
    n = len(line)
    chars = {}  #(index -> char) 

    for index in range(n):
        if line[index] in letters:
            chars[index] = line[index]

    for p in range(1, n + 1):
        # build the only pattern of length p that could work
        pattern = ["r"] * p            # free slots can be any letter
        for index, c in chars.items():
            pattern[index % p] = c     # known chars force their slot
        if validate_pattern("".join(pattern), chars):
            return p

    return n

def validate_pattern(pattern, chars):
    if len(pattern) == 0:
        return False
    # Check if the pattern can be applied to the line
    for index in chars:
        if chars[index] != pattern[index % len(pattern)]:
            return False 
    return True

with open("input.txt", "r") as f:
    data = f.read().splitlines()

    instructions = 0 
    whole = ""

    for line in data:
        instructions += min_instructions(line)
        whole += line

    print(instructions)
    print(min_instructions(whole))
