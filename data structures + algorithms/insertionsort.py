numbers = [6,101,47,65,21,-2.4]

for x in range(1,len(numbers)):
    a = numbers[x]
    for i in range(x-1,-1,-1):
        #print(numbers[x])
        #print(numbers[i])
        if a < numbers[i]:
            numbers[x],numbers[i] = numbers[i],numbers[x]
            x -= 1
        #print(numbers)
                    
print(numbers)
