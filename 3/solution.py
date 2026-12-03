import itertools

with open ("input.txt", "r") as file:
    data = file.read().strip().splitlines()

    squares = 0
    m,n = len(data), len(data[0])
    hashes = set() #inexes of hashes

    for row in range(m):
        for col in range(n):
            if data[row][col] == "#":
                hashes.add((row, col))

    hashes = {(r, c) for r, row in enumerate(data) for c, ch in enumerate(row) if ch == "#"}

    squares = 0
    #thinking of the square as a vector, we can find the other two points by rotating the vector 90 degrees
    #vector (a,b) when b=0 is standart square, when b>0 we can find the other two points by rotating the vector 90 degrees
    for x, y in hashes:
        for x2, y2 in hashes:
            a, b = x2 - x, y2 - y
            if a > 0 and b >= 0 and (x2 - b, y2 + a) in hashes and (x - b, y + a) in hashes:
                squares += 1
    print(squares)

            
