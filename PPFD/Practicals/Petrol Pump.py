import random

initialFilled = random.randint(1, 10)
todayPrice = 106.95
tankSize = 10

def isFull(currentFill):
    return currentFill >= tankSize

print("Welcome to My_Petrol_Pump")
print(f"Initial fuel in tank: {initialFilled}L / {tankSize}L")

if isFull(initialFilled):
    print("The tank is full.")
    print("Total cost: ₹0.00")
    print(f"Fuel filled in the tank: {initialFilled}L")
else:
    askToBeFilled = int(input("Enter the amount of petrol to be filled (or press 0 for full tank): "))

    if askToBeFilled == 0:
        toBeFilled = tankSize - initialFilled
    else:
        toBeFilled = askToBeFilled

    if initialFilled + toBeFilled > tankSize:
        toBeFilled = tankSize - initialFilled
        print("Tank limit reached. Filling to maximum capacity.")

    finalFill = initialFilled + toBeFilled
    totalCost = toBeFilled * todayPrice

    if isFull(finalFill):
        print("The tank is full.")

    print(f"Total cost: ₹{totalCost:.2f}")
    print(f"Fuel filled in the tank: {finalFill}L")
