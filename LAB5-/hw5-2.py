income = int(input())
status = input()
children = int(input())

tax_rate = 0

if income <= 150000:
    tax_rate = 0
elif income <= 300000:
    tax_rate = 5
elif income <= 500000:
    if children > 0:
        tax_rate = 8
    else:
        tax_rate = 10
else:
    if status == "Single":
        tax_rate = 20
    elif status == "Married":
        tax_rate = 15


if children > 2:
    tax_rate -= 3


tax = (income * tax_rate) / 100


print(round(tax))