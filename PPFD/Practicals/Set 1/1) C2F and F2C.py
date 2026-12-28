def C2F(C):
    return (C * 9/5) + 32

def F2C(F):
    return (F - 32) * 5/9

unitInput = int(input("Which unit of temperature you are inserting the value? Insert the Number\n\
1)Celcuis\n\
2)Fahrenheit\n"))
try:
    if unitInput == 1:
        temp = float(input("Enter the temperature in Celcius : ")) 
        print(f"{temp}°C is {C2F(temp)} °F")
        
    elif unitInput == 2:
        temp = float(input("Enter the temperature in Farenheit : "))
        print(f"{temp}°F is {F2C(temp)} °C")
        
    else:
        print("Please enter a valid input")

except:
    print("Please enter a valid input")