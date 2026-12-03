

with open ("input.txt", "r") as file:
    data = file.read().strip().splitlines()

    squares = 0
    m,n = len(data), len(data[0])
    hashes = set() #inexes of hashes

    for row in range(m):
        for col in range(n):
            if data[row][col] == "#":
                hashes.add((row, col))

    for x, y in hashes:
        for step in range(1, min(m-x, n-y)):
            if (x+step, y) in hashes and (x, y+step) in hashes and (x+step, y+step) in hashes:
                squares += 1

    print(squares)
            
