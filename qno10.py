age = int(input("Enter age: "))
income = float(input("Enter monthly income: "))
credit_score = int(input("Enter credit score: "))

if 21 <= age <= 60 and income >= 30000 and credit_score >= 700:
    print("Loan Approved.")
else:
    print("Loan Rejected.")