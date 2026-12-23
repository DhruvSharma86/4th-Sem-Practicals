print("Mini_Base_Converter")

def toBinary(n):
    return bin(n)

def toOctal(n):
    return oct(n)

def toHexaDecimal(n):
    return hex(n)

while True:
    try:
        choice = int(input("\nEnter your choice to which base\n1) Binary\n2) Octal\n3) Hexadecimal\n4) Exit\n> "))
        
        if choice == 4:
            print("Exiting...")
            break
            
        if choice in (1, 2, 3):
            n = int(input("Enter the number you want to convert: "))
            if choice == 1:
                print(toBinary(n))
            elif choice == 2:
                print(toOctal(n))
            elif choice == 3:
                print(toHexaDecimal(n))
        else:
            print("Please enter a valid choice (1-4)")
            
    except ValueError:
        print("Please enter valid numeric input")
