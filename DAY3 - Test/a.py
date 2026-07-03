import math
try:
    a = float(input("Enter a number: "))
    choice =int(input("\n1. Natural Log\n2.Square root\n"))
    if(choice == 1):
        result = math.log(a)
        print(f"The natural log of {a} is {result}")
    if(choice == 2):
        result = math.sqrt(a)
        print(f"The square root of {a} is {result}")
    else:
        print("Enter either 1 or 2")
except ValueError:
    print("Enter valid input!")