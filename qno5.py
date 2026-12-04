marks = int(input("enter a number"))
if marks >100:
    print("invalid marks")
elif marks >=90:
    print("A+")
elif marks >=80:
    print("A")
elif marks >=70:
    print("B+")
elif marks >=60:
    print("B")
elif marks >=50:
    print("C")
elif marks >=40:
    print("D")
elif marks<40:
    print("E")
else:
    print("invalid marks")