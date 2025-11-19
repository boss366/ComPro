point_working = int(input()) 
upset = int(input())   
Boss_opinion = input().strip()
if point_working >= 85 and upset < 5:
    if Boss_opinion == "Excellent":
        print("3 Month Bonus")
    elif Boss_opinion == "Good":
     print ("2 Month Bonus")
    else:  
        print("Skill Development Program")
elif point_working < 60 and upset > 10:
    print("Warning and Improvement Plan")
else:
    print("Skill Development Program")
