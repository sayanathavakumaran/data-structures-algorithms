numbers = [21,9,6,7,1,4]

for i in range(len(numbers)-1):
    for x in range(len(numbers)-i-1):
        if numbers[x] > numbers[x+1]:
            numbers[x],numbers[x+1] = numbers[x+1],numbers[x]
print(numbers)

numbers = [21,9,6,7,1,4]

for i in range(len(numbers)-1):
    for x in range(len(numbers)-i-1):
        if numbers[x] < numbers[x+1]:
            numbers[x],numbers[x+1] = numbers[x+1],numbers[x]
print(numbers)