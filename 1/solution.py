from collections import Counter
import time 

def solution(values):
    #simple counter aka dictionary O(n)
    solution = None

    most_common =  map(lambda x: int(x[0]), Counter(values).most_common(3))

    for num in most_common:
        if solution is None:
            solution = num
        else:
            solution *= num
    
    return solution

with open("input.txt", mode="r", encoding="utf-8") as f:

    values = f.readlines()

    t1 = time.time()
    print(solution(values))
    t2 = time.time()

    print("Time taken: ", t2-t1)
