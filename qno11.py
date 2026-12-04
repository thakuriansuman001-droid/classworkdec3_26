salary = float(input("Enter your salary: "))
years = float(input("Enter your years of service: "))

if years > 5:
    bonus = salary * 5 / 100
else:
    bonus = 0

print(f"Net bonus amount: {bonus}")