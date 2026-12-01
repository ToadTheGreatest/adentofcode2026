# most common numbers in list mutiplied together

nums = []
with open("./d1_numbers") as file:
    nums = file.read().splitlines()

data = {}

for number in nums:
    if number not in data.keys():
        data[number] = nums.count(number)

data = dict(sorted(data.items(), key=lambda item: item[1]))
sortednums = list(data.keys())
highnumsNOTMAPPED = sortednums[len(sortednums)-3:]
highnums = list(map(int, highnumsNOTMAPPED))
print(highnums)
print(highnums[0]*highnums[1]*highnums[2])
