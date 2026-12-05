from collections import deque

def press(number, button, cap=False):
    # returns the displayed value after pressing one button
    button = button.replace("[", "").replace("]", "")

    if ("->") in button:
        left, right = button.split("->")
        new_number = str(int(number.replace(left, right)))  # drop leading zeros
    elif ("*") in button:
        new_number = str(int(number) * int(button.replace("*", "")))
    elif ("/") in button:
        new_number = str(int(number) // int(button.replace("/", "")))
    elif button =="oct":
        new_number = oct(int(number))[2:]
    elif button =="bksp":
        new_number = str(int(number) // 10)
    else:
        if number == "0":
            new_number = button
        else:
            new_number = number + button

    # screen shows max 4 digits: if the result would exceed that, the button does nothing
    if cap and len(new_number) > 4:
        return number
    return new_number

def solution(operations, max_presses=None, cap=False):
    # BFS over displayed values; BFS reaches every value with the fewest presses,
    # so tracking depth per value is enough to respect max_presses
    seen = {"0"}
    q = deque([("0", 0)])   # (displayed value, number of presses)

    while q:
        number, depth = q.popleft()
        if depth == max_presses:
            continue   # can't press any more buttons

        for operation in operations:
            new_number = press(number, operation, cap)

            if new_number not in seen:
                seen.add(new_number)
                q.append((new_number, depth + 1))

    return sum(int(number) for number in seen)

with open("input.txt", "r") as f:
    operations = f.read().split()

    print(solution(operations, max_presses=3))   # part 1
    print(solution(operations, cap=True))        # part 2
