file = open("test.txt", "r", encoding="utf-8")
content = file.read() # Чтение (вывод) файла
file.close() # Важно закрыть файл после чтения

print(content)

# С конструкцией with файл автоматически закроется после последней команды в with
with open("test.txt", "r", encoding="utf-8") as file:
    content = file.read()

print(content)

# "r"  - чтение read (по умолчанию)
# "w"  - запись write (перезаписывает файл)
# "a"  - добавляет в конец файла append
# "r+" - чтение и запись

# Режим "w" - перезапись (если файл не сущевстует, то будет создан, если существует - перезапишится)
with open("output.txt", "w", encoding="utf") as file:
    file.write("Привет, это мой первый записанный файл через python \n")
    file.write("А это вторая bo \n")

# Режим "a" - добавляет строку в конец файла, после остальных записей (никогда их не заменит)
with open("output.txt", "a", encoding="utf") as file:
    file.write("А это строка добавлена в конце, позже (честно)")

# Методы чтения файлов

with open("output.txt", "r", encoding="utf-8") as file:
    # read() - читает и выводит файл как одну строку
    content = file.read()
    print("Весь файл: ")
    print(content)

with open("output.txt", "r", encoding="utf-8") as file:
    #readline() - читает только одну строку каждый вызов
    line1 = file.readline()
    line2 = file.readline()
    print("Первая строка: ", line1)
    print("Вторая строка: ", line2)

with open("output.txt", "r", encoding="utf-8") as file:
    #readlines() - читает все строки и заносит их в список
    lines = file.readlines()
    print("Все наши строки в список:")
    for line in lines:
        print(line.strip()) #strip() - убирает лишние пробелы и переносы строк
    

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
    content = file.readlines()
    print(content)
    
    