import random
import math


# 1. 
lst = [10, 20, 30, 40, 50]
tanlangan = random.choice(lst)
lst.remove(tanlangan)
print("1-tanlangan:", tanlangan)
print("1-qolgan:", lst)


# 2.
num = random.randint(1, 1000)
print("2-son:", num)
print("2-kvadrat:", num * num)


# 3.
parol = ''.join(random.choice("0123456789") for _ in range(6))
print("3:", parol)


# 4. 
num2 = random.randint(1, 10)
print("4-son:", num2)
print("4-faktorial:", math.factorial(num2))


# 5. 
satr = "Assalomu alaykum"
print("5:", random.choice(satr))


# 6. 
num3 = random.randint(0, 50)
print("6-son:", num3)
print("6:", "bo'linadi" if num3 % 7 == 0 else "bo'linmaydi")


# 7. 
n = random.randint(1, 4)
print("7-son:", n)

if n == 1:
    print("7: Birinchi variant tanlandi")
elif n == 2:
    print("7: Ikkinchi variant tanlandi")
elif n == 3:
    print("7: Uchinchi variant tanlandi")
else:
    print("7: To'rtinchi variant tanlandi")
