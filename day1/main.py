def get_input(filename="input.txt"):
    file = open(filename, "r")
    out = []
    for line in file:
        num = int(line.strip())
        out.append(num)
    file.close()
    return out

def get_counts(ids):
    count = {}
    for id in ids:
        if id in count:
           count[id] = count[id] + 1
        else:
           count[id] = 1
    return count

def part_one(count):
    nums = []
    for key in count:
        if len(nums) < 3:
            nums.append((count[key], key))
        else:
            nums.sort()
            if nums[0][0] < count[key]:
                nums[0] = (count[key], key)

    print(nums)
    return nums[0][1] * nums[1][1] * nums[2][1]

def part_two(count):
    nums = []
    for key in count:
        if len(nums) < 3:
            nums.append((count[key], key))
        else:
            nums.sort()
            if nums[2][0] > count[key]:
                nums[2] = (count[key], key)
            nums.sort()

    print(nums)
    return nums[0][1] * nums[1][1] * nums[2][1]

counts = get_counts(get_input())
print(part_one(counts))
print(part_two(counts))