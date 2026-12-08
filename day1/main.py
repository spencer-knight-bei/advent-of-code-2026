def get_input(filename="input.txt"):
    with open(filename, "r") as file:
        return [int(line) for line in file]

def get_counts(ids):
    count = {}
    for id in ids:
        count[id] = count.get(id, 0) + 1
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
            if nums[-1][0] > count[key]:
                nums[2] = (count[key], key)

    print(nums)
    return nums[0][1] * nums[1][1] * nums[2][1]

counts = get_counts(get_input())
print(part_one(counts))
print(part_two(counts))