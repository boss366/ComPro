filename = "C:\\Users\\usEr\\OneDrive\\เดสก์ท็อป\\LAB5-\\lab_1"
with open('lab_1', 'r', encoding = 'utf-8') as f:
    content = f.read()
    words = content.split()
    print(f"จำนวนคำทั้งหมด: {len(words)} คำ")