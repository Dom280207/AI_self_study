# check whether a number is a fibonacci number or not
def isFibonacciNumber(num, a = 0,b = 1):
    if num == a: return True
    if num < a: return False
    a,b = b, a+b
    return isFibonacciNumber(num,a,b)
myNum = int(input("Enter a number: "))
print("A Fibonacci number!" if isFibonacciNumber(myNum) else "A normal number!")
