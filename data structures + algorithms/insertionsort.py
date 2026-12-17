numbers = [21,9,4,6,1,7]

for x in range(1,len(numbers)):
    for i in range(x-1,-1,-1):
        if numbers[x] < numbers[i]:
            numbers[x],numbers[i] = numbers[i],numbers[x]

print(numbers)