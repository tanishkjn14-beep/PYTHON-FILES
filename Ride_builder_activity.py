print("=============================================")
print("          WELCOME TO RIDE BUILDER!           ") 
print("=============================================")

print("step 1: Pick your vehicle")
print("  1 - Bike")
print("  2 - Car")

choice = int(input("Enter 1 or 2: "))

if choice == 1:
    print("Step 2: Pick your bike type")
    print("  1 - scooty")
    print("  2 - Mountain Bike")
    bike_type = int(input("Enter 1 or 2: "))

    if bike_type == 1:
        print("you picked    : Scooty")
        print("Top speed     : 80 km/h")
        print("Best for      : city roads")
    elif bike_type == 2:
        print("you picked    : Mountain Bike")
        print("Top speed     : 40 km/h")
        print("Best for      : off-road trails")
    else:
        print("This is not a valid choice please try again later.")

elif choice == 2:
    print("step 2: Pick your car type")
    print("     1 - Sedan")
    print("     2 - Suv")

    car_type = int(input("Enter 1 or 2: "))

    if car_type == 1:
        print("You picked   : Sedan")
        print("Seats        : 5 passengers")
        print("Best for     : Family trips")
    else:
        print("You picked   : Suv")
        print("Seats        : 7 passengers")
        print("Best for     : off-road adventures")

else:
    print("That was not a valid choice.")
    print("Please enter 1 for Bike or 2 for car.")

print("=============================================")
print("          Your custom ride is ready!\n          Enjoy the journey!          ") 
print("=============================================")