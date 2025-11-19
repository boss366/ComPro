visit_count = {}

with open("C:\\Users\\usEr\\OneDrive\\เดสก์ท็อป\\LAB5-\\txt_5", "r", encoding="utf-8") as file:
    for line in file:
        parts = line.strip().split()
        if len(parts) >= 2:
            date = parts[0]
            visit_count[date] = visit_count.get(date, 0) + 1

with open("daily_report.txt", "w", encoding="utf-8") as report:
    report.write("\n\n")
    for date, count in sorted(visit_count.items()):
        line = f"{date}: {count} ครั้ง\n"
        report.write(line)
        print(line, end="")

