num1 = int(input("Vvedite 1 chislo: "))
num2 = int(input("Vvedite 2 chislo: "))
5
# + - * / %
char =  str(input("Vvedite znak + - * / %: "))

if(char == "+"):
   print(num1 + num2)
elif(char == "-"):
   print(num1 - num2)
elif(char == "*"):
   print(num1 * num2)
elif(char == "/"):
   print(num1 / num2)
elif(char == "%"):
   print(num1 % num2)
else:
   print("Ti pereputal")