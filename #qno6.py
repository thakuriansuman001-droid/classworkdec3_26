#qno6
#Create a simple calculator that performs one of four operations. +, -, *,
#/ based on user choice. Print the result of the operation. If the
#operator is invalid, print invalid operator

number = float(input("enter a number:"))
operator = input("enter an operator (+, -, *, /):")
number2 = float(input("enter a second number:"))
if operator == "+":
    print(number + number2)
elif operator == "-":
    print(number - number2)
elif operator == "*":
    print(number * number2)
elif operator == "/":
    if number2 != 0:
        print(number / number2)
    else:
        print("error")
else:
    print("invalid operator or invalid number")