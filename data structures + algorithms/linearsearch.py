list = [21,9,6,1,7,10,11,22]
number = int(input("which number do you want to search for? "))

for x in range(len(list)):
    if list[x] == number:
        print(f"{number} is in the position {x+1} of the list")
        break
else:
    print(f"{number} is not found in the list")