import csv

with open("C:\\Users\\usEr\\Downloads\\data lab15_4.csv", "r", encoding="utf-8") as file:
    reader = csv.DictReader(file)
    with open("results.txt", "w", encoding="utf-8") as out:
        for i in reader:
            name = i['Name'].strip()
            score = int(i['Score'].strip())

            if score >= 70:
                result = "Pass"
            else:
                result = "Fail"

            out.write(f"{name}: {result}\n")
            print(f"{name}: {result}")

