from collections import Counter

def solution(data):

    helper = {"r":0, "o": 1, "y": 2, "g":3, "b": 4, "v":5}

    last = "r"
    distance = 0

    for elem in data:

        if helper[elem] > helper[last]:
            distance += helper[elem] - helper[last]
        else:
            distance += 6 - (helper[last] - helper[elem])
        
        last = elem

    return distance

def rearange(data):

    counter = Counter(data)

    new_data = ""

    tmp = "rvbgyo"

    for elem in tmp:
        if counter[elem] > 0:
           new_data += elem * counter[elem]

    return new_data


with open("input.txt", "r") as f:

        data = f.read().strip()
        print(solution(data))
        print(solution(rearange(data)))



        
            