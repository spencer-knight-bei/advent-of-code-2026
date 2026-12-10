def get_input(filename="day3\\input.txt"):
    map=[]
    with open(filename, "r") as file:
        for row, line in enumerate(file):
            row_arr = []
            for ch in line:
                if ch == "#":
                    row_arr.append(1)
                elif ch == ".":
                    row_arr.append(0)
            map.append(row_arr)
    return map

def part_one(map):
    squares = 0
    for row in range(0, len(map)):
        for col in range(0, len(map[0])):
            if map[row][col] == 1 and col + 1 < len(map):
                for j in range(col + 1, len(map[0])):
                    if map[row][j] == 1:
                        diff = j - col
                        if row + diff < len(map):
                            if map[row + diff][col] == 1 and map[row + diff][j] == 1:
                                squares += 1
    return squares

def is_square(map, row, col, diffy, diffx):
    if col - diffy >= 0:
        if row + diffy + diffx < len(map):
            if map[row + diffx][col - diffy] == 1:
                if map[row + diffx + diffy][col - diffy + diffx] == 1:
                    #print(f"row: {row}, col: {col}\ndiffx: {diffy}, diffy: {diffx}\n")
                    return True
    return False

def rotated_squares(map, row, col):
    squares = 0
    for i in range(col + 1, len(map[0])):
        for j in range(row + 1, len(map)):
            if map[j][i] == 1:
                if is_square(map, row, col, j - row, i - col):
                    squares += 1
    return squares

def part_two(map):
    squares = 0
    for row in range(0, len(map)):
        for col in range(0, len(map[0])):
            if map[row][col] == 1:
                squares += rotated_squares(map, row, col)
    return squares + part_one(map)

print(f"part 1: {part_one(map)}")
print(f"part 2: {part_two(map)}")