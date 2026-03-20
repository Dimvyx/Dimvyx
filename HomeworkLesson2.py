cina = int(input("Введи ціну однієї книги: "))

for i in range(1, 6):
    print(f"{i}: 00000")

chislo = -10
while chislo <= 10:
    print(chislo)
    chislo += 1 

count = 0

while True:
    kilkist = int(input("Введи число: "))
    
    if kilkist == 0:
        break
    
    if kilkist % 2 == 0:
        count += 1

print("Кількість парних чисел:", count)