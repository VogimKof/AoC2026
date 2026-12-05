# we coulkd check all combinations n^3
#but we could check if A operation B == B operation A (if so we combine them resulting in half the operations)
from collections import deque

def solution(operations):

    q = deque([("", 0)])   # (combination, number of operations applied)
    obtainable_combinations = set()

    #generating all combinations of operations (max 3 operations)
    while q:

        combination, depth = q.popleft()
        if depth == 3:
            continue   # already 3 operations, don't extend further

        for operation in operations:

            new_combination = (operation + " " + combination).strip()

            if new_combination not in obtainable_combinations:
                obtainable_combinations.add(new_combination)
                q.append((new_combination, depth + 1))

    obtainable_numbers = set()

    for combination in obtainable_combinations:
        obtainable_numbers.add(apply_operation(combination))

    return sum(obtainable_numbers)

def apply_operation(operation):

    buttons = operation.split()
    number = "0"

    for button in buttons:
        button = button.replace("[", "").replace("]", "")

        if ("->") in button:
            left, right = button.split("->")
            number = str(int(number.replace(left, right)))  # drop leading zeros
        elif ("*") in button:
            number = str(int(number) * int(button.replace("*", "")))
        elif ("/") in button:
            number = str(int(number) // int(button.replace("/", "")))
        elif button =="oct":
            number = oct(int(number))[2:]
        elif button =="bksp":
            number = str(int(number) // 10)
        else:
            if number == "0":
                number = button
            else:
                number += button

    return int(number)

with open("input.txt", "r") as f:
    operations = f.read().split()

    print(solution(operations))

    