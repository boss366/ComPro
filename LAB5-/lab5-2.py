
role = input().strip()       
user_dept = input().strip()      
data_type = input().strip()     
data_dept = input().strip()      
time_str = input().strip()       
hour = int(time_str.split(":")[0])
minute = int(time_str.split(":")[1])
minutes = hour * 60 + minute
access_granted = False

if role == "Admin":
    access_granted = True

elif role == "Manager":
    if data_type == "Public":
        access_granted = True
    elif data_type == "Department" and data_dept in ["IT", "HR"]:
        access_granted = True
    elif data_type == "Confidential":
        if 8 * 60 <= minutes <= 17 * 60: 
            access_granted = True


elif role == "Employee":
    if data_type == "Public":
        access_granted = True
    elif user_dept == data_dept:  
        access_granted = True


if access_granted:
    print("Access Granted")
else:
    print("Access Denied")
