import csv
with open("C:\\Users\\usEr\\Downloads\\data_lab15_2.csv", "r", encoding = "utf-8")as file:
    reader = csv.DictReader(file)
    for i in reader:
        name = i['Name']
        math_score = float(i['Math'])
        science_score = float(i['Science'])
        eng_score = float(i['English'])
        total = (math_score + science_score + eng_score)/3
        print(f"{name}: {total:.2f}")
