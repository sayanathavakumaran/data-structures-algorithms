'''def multiply(num1,num2):
    if num1 == 1:
        return num2
    else:
        return num2 + multiply(num1-1,num2)
'''
def multiply(num1,num2):
    return num1 * num2
num1 = int(input("enter a number: "))
num2 = int(input("enter another number: "))
mult = multiply(num1,num2)
print(f"{num1} multiplied by {num2} is {multiply(num1,num2)}")