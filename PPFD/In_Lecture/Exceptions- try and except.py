try:
    n = int(input("Number : "))
    print(10 / 0)
except ZeroDivisionError:
    print("Cannot Divide by Zero")
except ValueError:
    print("Enter digits only")
else:
    print("No Error")
finally:
    print("Always runs")
    
    
age = -1
if age<0:
    raise ValueError("Age can never be less than zero")