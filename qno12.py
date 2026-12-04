age = int(input("Enter age: "))
gender = input("Enter gender (M/F): ").upper()
days = int(input("Enter number of days: "))

wage_per_day = 0

if 18 <= age < 30:
    if gender == "M":
        wage_per_day = 700
    elif gender == "F":
        wage_per_day = 750
elif 30 <= age <= 40:
    if gender == "M":
        wage_per_day = 800
    elif gender == "F":
        wage_per_day = 850

if wage_per_day == 0:
    print("Invalid age or gender. No wage rate available.")
else:
    total = wage_per_day * days
    print(f"Wage per day: Rs {wage_per_day}")
    print(f"Total wages for {days} days: Rs {total}")