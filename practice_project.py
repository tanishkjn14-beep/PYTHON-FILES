name = input("please provide your name here ")
age = int(input("you are requested to provide your age before proceeding ahead here "))
if age >= 18:
    print()
else:
    to_wait = 18 - age
if age >= 18:
    print(name," You are allowed to get the driving licence")
    print("go and get it now!")
    choice = int(input("What ride do you prefer?   1 - car, 2 - bike "))
    if choice == 1:
        print("You have selected car")
    elif choice == 2:
        print("You have selected bike")
    else:
        print("Error! Try again")
else:
    print("sorry", name, "to say that you are not eligible for the driving licence.")
    print("you can come back after", to_wait, "years")