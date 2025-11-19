salary = int(input())
age = int(input())
credit = input()
guarantor = input()

if salary >= 50000:
    if 25 <= age <= 55:
        if credit == "Excellent":
            print(salary * 10)
        elif credit == "Good":
            print(salary * 7)
        elif credit == "Fair":
            print(salary * 5)
        else:
            print("Loan Denied")
    else:
        print("Loan Denied")
else:
    if guarantor == "Yes" and credit == "Excellent":
        print(salary * 3)
    else:
        print("Loan Denied")