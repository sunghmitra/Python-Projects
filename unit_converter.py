def convert_length():
    print("/n1.kilometer to miles")
    print("2.miles to kilometer")
    choice=int(input("enter your choice:"))

    if choice==1:
        km=float(input("enter kilometer:"))
        miles=km*0.621371
        print(f"{km}km={miles:.3f}")

    elif choice==2:
        miles=float(input("enter miles:"))
        km=miles/0.621371
        print(f"{miles}miles={km:.3f}km")


def convert_temp():
    print("1.celcius to fahrenheit")
    print("2.fahrenheit to celcius")
    choice=int(input("enter your choice:"))

    if choice==1:
        cel=float(input("enter celcius:"))
        fah=(cel*9/5)+35
        print(f"{cel}celcius={fah:.2f}fahrenheit")

    elif choice==2:
        fah=float(input("enter fahrenheit:"))
        cel=(fah-32)*5/9
        print(f"{fah}fahrenheit={cel:.2f}celcius")


def convert_weight():
    print("1.kilogram to pounds")
    print("2.pounds to kilogram")
    choice=int(input("enter your choice:"))

    if choice==1:
        kg=float(input("enter kilogram:"))
        lb = kg * 2.20462
        print(f"{kg}kg={lb:2f}pounds")

    elif choice==2:
        lb=float(input("enter pounds:"))
        kg=lb/2.20462
        print(f"{lb}pounds={kg:.2f}kg")

while (True):
    print("\n--------UNIT CONVERTER-------")
    print("1. length")
    print("2. temperature")
    print("3.weight")
    print("4. exit")

    option=int(input("enter your choice:"))

    if option==1:
        convert_length()
    elif option==2:
        convert_temp()
    elif option==3:
        convert_weight()
    elif option==4:
        print("you are exiting the UNIT CONVERTER")
        break

    else:
        print("invalid choice.try again")

    

