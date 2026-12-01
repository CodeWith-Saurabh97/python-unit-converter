# PROJECT: Unit Converter: a menu-based program that converts length, weight and temperature
# (km-miles, kg-lb, C-F).
print("===== WELCOME TO UNIT CONVERTER =====")
while True:
    print("1. KM to miles")
    print("2. KG to LB ")
    print("3. celcius to fahranhite")
    print("4. exit")
    choice = int(input("enter your choice"))
    if (choice == 1):
        length = float(input("enter the distance in KM"))
        distance = length *0.621371
        print(distance)
    elif (choice == 2):
        weight = int(input("enter the weight in KG"))
        pound = weight * 2.20462
        print(pound)
    
    elif (choice == 3):
        temperature = int(input("enter the temp in celcius"))
        temp = (temperature*9/5)+32
        print(temp)
    elif(choice == 4):
        print("EXIT")
    else:
        print("invalid choice")






