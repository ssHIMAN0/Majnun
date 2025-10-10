with open("numbers.txt", "w", encoding="utf-8") as file:
    file.write("1 \n")
    file.write("2 \n")
    file.write("3 \n")
    file.write("4 \n")
    file.write("5 \n")
    file.write("6 \n")
    file.write("7 \n")
    file.write("8 \n")
    file.write("9 \n")
    file.write("10 \n")
    
with open("numbers.txt", "r", encoding="utf-8") as file:
    numbers_file = file.readlines()
print (numbers_file)
temp = 0

with open("numbers.txt", "r", encoding="utf-8") as file:
    for i in numbers_file:
        temp = temp +int(i.strip())
        print(i.strip())
    print("Сумма ", temp)
    