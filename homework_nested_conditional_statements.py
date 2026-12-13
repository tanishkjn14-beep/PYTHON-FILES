print("🌴✈️  Welcome to Holiday Planner! 🏖️🏔️")
choice = int(input("choose - 1 for beach holiday and 2 for mountain holiday.👉 "))
if choice == 1:
    print("Great choice!")
    choice_b = int(input("choose - 1 for swimming 2 for surfing "))
    if choice_b == 1:
        print("PLACE: Beach")
        print("ACTIVITY: Swimming")
        print("Enjoy!")
    elif choice_b == 2:
        print("PLACE: Beach")
        print("ACTIVITY: Surfing")
        print("Enjoy!")
    else:
        print("Error!")
elif choice == 2:
    print("Great choice")
    choice_b = int(input("choose - 1 for Trekking, 2 for camping "))
    if choice_b == 1:
        print("PLACE: Mountains")
        print("ACTIVITY: Trekking")
        print("Enjoy!")
    elif choice_b == 2:
        print("PLACE: Mountains")
        print("ACTIVITY: Camping")
        print("Enjoy!")
    else:
        print("Error!")
else:
    print("Error!")