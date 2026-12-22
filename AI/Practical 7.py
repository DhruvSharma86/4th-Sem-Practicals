#Write a prolog program to Calculate Factorial

n = int(input("Enter the number : "))
def Factorial(n):
  if n < 0:
    return "Can't be less than 1"
  elif n == 1:
    return 1;
  else:
    return n * Factorial(n-1)
print(Factorial(n))