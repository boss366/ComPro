p=int(input())
t=input()
m=input()
d=input()
y=int(input())
th=int(t[:2])
tm=int(t[3:])
n=30
s=1
if d=='Weekend':
    s=0.1
if th>11:
    n=n-30
if((th>11 and tm>=n) and (th<13 and tm<=30)) or ((th>18 and th<20)):
    if p > 6 and m=='VIP':
            print('Reservation Confirmed')
            print('Deposit 500 Baht')
            if d == 'Weekend':
                print(f'Service Charge {y*.1:.0f} Baht')
    elif p<=6 and m!='Guest':
        print('Reservation Confirmed')
        print('Deposit 200 Baht')
        if d == 'Weekend':
            print(f'Service Charge {y*.1:.0f} Baht')
    elif m=='Regular':
        print('Reservation Denied - VIP Required')
    else:
        print('Reservation Denied - Membership Required')
else:
    print('Reservation Confirmed\nDeposit 0 Baht')