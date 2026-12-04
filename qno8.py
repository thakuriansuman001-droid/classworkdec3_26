current_floor = 5
requested_floor = 3

if requested_floor > current_floor:
    print("Lift should go UP.")
elif requested_floor < current_floor:
    print("Lift should go DOWN.")
else:
    print("Lift stays at the current floor.")