#Write a prolog program to create Fibonacci Series

n = int(input('Enter a value: '))

def Fibo(n):
  a,b = 0,1
  while n > 0:
    print(a, end = " ")
    a,b = b, a+b
    n -= 1
    
Fibo(n)