'''def power(num,powe):
    return "the power of " + str(num) + " is " + str(num ** powe)

num = int(input("enter a number: "))
powe = int(input("enter the number you want to exponentiate by: "))
print(power(num,powe))'''

def power(num,exp):
    if exp == 1:
        return num
    else:
        return num * power(num,exp-1)

num = int(input("enter a number: "))
exp = int(input("enter the number you want to exponentiate by: "))
powe = power(num,exp)
print(f"{num} to the power of {exp} is {powe}")