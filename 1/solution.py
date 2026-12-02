from collections import Counter
import time 


def solution(func, values):
    # O(n)
    solution = None
    target = func(values)

    for num in target:
        if solution is None:
            solution = num
        else:
            solution *= num
    
    return solution


def most_common(values):
    return map(lambda x: int(x[0]), Counter(values).most_common(3))

def least_common(values):
    return map(lambda x: int(x[0]), Counter(values).most_common()[-3:])

with open("input.txt", mode="r", encoding="utf-8") as f:

    values = f.read().strip().splitlines()

    t1 = time.time()
    print(solution(most_common, values))
    print(solution(least_common, values))
    t2 = time.time()

    print("Time taken: ", t2-t1)
