#Without using Recursion: 
num = int(input("Enter a number: "))
fact = 1
if(num == 0 or num ==1):
    print(f"Factorial of {num} is: 1.")
else:
    for i in range(1, num+1):
        fact = fact * i
    print(f"Factorial of {num} is: {fact}.") 
        
        
#Using Recursion: 
num = int(input("Enter a number: "))
def factorial(num):
    if num == 1 or num == 0:
        return 1 
    else: 
        return num * factorial(num-1) 
r = factorial(num)
print(f"Factorial of {num} is:",r)