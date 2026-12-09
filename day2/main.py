from collections import Counter

waypoints = "roygbvroygbv"

def get_input(filename="input.txt"):
    out = []
    with open(filename, "r") as file:
        for line in file:
            for ch in line:
                out.append(ch)
    return out

distances = {}
def distance_from(starting_char, ending_char):
    if starting_char == ending_char:
        return 6
    combined = starting_char + ending_char
    if combined in distances:
        return distances[combined]
    start = 0
    for i, ch in enumerate(waypoints):
        if ch == starting_char:
            start = i
            break
    for i, ch in enumerate(waypoints):
        if not i < start: 
            if ch == ending_char:
                distances[combined] = i - start
                return i - start

def max_dist(start, count):
    a = False
    for ch in reversed(waypoints):
        if ch == start:
            a = True
        elif a and ch in count:
                return ch

def part_one(input):
    dist = 0
    curr = "r"
    for instruction in input:
        dist = dist + distance_from(curr, instruction)
        curr = instruction
    return dist

def part_two(input):
    dist = 0
    count = Counter(input)
    curr = "r"
    while(len(count) > 0):
        if curr in count:
            dist = dist + 6
            if count[curr] == 1:
                count.pop(curr)
            else:
                count[curr] = count[curr] - 1
        else:
            max = max_dist(curr, count)
            dist += distance_from(curr, max)
            curr = max
            if count[curr] == 1:
                count.pop(curr)
            else:
                count[curr] -= 1

    return dist


puzzle_input = get_input("day2\\input.txt")
print(f"part one: {part_one(puzzle_input)}")
print(f"part two: {part_two(puzzle_input)}")