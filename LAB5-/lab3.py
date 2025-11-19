name = input("")
age = input("")

with open("txt_3", "a", encoding="utf-8") as f:
    f.write(name + " " + age + "\n")

