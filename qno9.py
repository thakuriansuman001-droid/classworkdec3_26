light = input("Enter the light color (red/yellow/green): ").lower()

if light == "red":
    print("STOP")
elif light == "yellow":
    print("GET READY / SLOW DOWN")
elif light == "green":
    print("GO")
else:
    print("Error: Invalid color entered.")