situation = input().strip().title()
if situation == "Forest":
    path_choice = input().strip().title()
    if path_choice == "Straightpath":
        time = input().strip().title()
        if time == "Night":
            print("Wolf Attack")
        else:
            print("Safe")
    elif path_choice == "Detourpath":
        compass = input().strip().lower()
        if compass == "yes":
            print("Find Exit")
        else:
            print("Lost")
elif situation == "River":
    swim = input().strip().lower()
    if swim == "yes":
        current = input().strip().lower()
        if current == "strong":
            print("Drowning Risk")
        else:
            print("Safe")
    else:
        bridge = input().strip().lower()
        if bridge == "yes":
            print("Cross Safely")
        else:
            print("Need alternative")