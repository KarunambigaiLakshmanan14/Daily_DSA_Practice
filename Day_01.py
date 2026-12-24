numbers = [20, 0, 140, 0, 3, 0, 6, 0]

for i in range(len(numbers)-1, -1, -1):
    if numbers[i] == 0:
        numbers.pop(i)

print(numbers)