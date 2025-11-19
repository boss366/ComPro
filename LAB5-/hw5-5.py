weather = input()
wind = int(input())
passengers = int(input())
seats = int(input())
status = input()
fuel = input()
storm = int(input())
if weather == "Good" and wind < 40:
    percent = (passengers / seats) * 100
    if percent > 50:
        if status == "Checked" and fuel == "Sufficient":
            print("Flight Approved")
        else:
            print("Flight Not Approved")
    else:
        print("Flight Not Approved")
elif weather == "Bad":
    if storm >= 3:
        print("Flight Cancelled")
    else:
        print("Flight Delayed")
else:
    print("Flight Not Approved")