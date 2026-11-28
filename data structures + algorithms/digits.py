def digits(num):
    if num == "":
        return 0
    else:
        return 1 + digits(num[1:])

def add(num):
    if num == "":
        return 0
    else:
        return int(num[0]) + add(num[1:])
    
num = input("enter a number: ")
dig = digits(num)
tot = add(num)
print(f"the number of digits in {num} is {dig}")
print(f"the total of the digits of {num} is {tot}")