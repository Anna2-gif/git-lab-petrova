import math
import random

##номер 1
a = [[random.randint(1, 15) for j in range(6)] for i in range(3)]
r = float(input())

vs = 4 / 3 * math.pi * r**3

k = 0 #счетчик подходящих столбцов

for j in range(6):
    v = a[0][j] * a[1][j] * a[2][j]
    if v > vs:
        print("столбец", j + 1, "объем", v)
        k = k + 1
print(k)



##номер 2.1
a = [[random.randint(-10, 10) for j in range(10)] for i in range(2)]
r = int(input())

for j in range(10):
    x, y = a[0][j], a[1][j]
    if x*x + y*y != r*r:
        print("точка не на окружности", x, y)
        break
else:
    print("рассмотрен весь массив")


## номер 2.2
a = [[random.randint(-10, 10) for j in range(10)] for i in range(2)]
r = int(input())

j = 0 # номер текущего столбца
found = True
while j < 10 and found:
    x, y = a[0][j], a[1][j]
    if x*x + y*y != r*r:
        print("точка не на окружности", x, y)
        found = False
    j = j + 1
if found == True:
    print("рассмотрен весь массив")



## номер 2.3
a = [[random.randint(-10, 10) for j in range(10)] for i in range(2)]
r = int(input())

def proverka(a, r):
    for j in range(10):
        x, y = a[0][j], a[1][j]
        if x*x + y*y != r*r:
            print("точка не на окружности", x, y)
            return
    print("рассмотрен весь массив")
proverka(a, r)


    
## номер 3
n = int(input()) # кол-во строк
m = int(input()) # кол-во столбцов

a = [[random.randint(-10, 10) for j in range(m)] for i in range(n)]
for i in range(n):
    a[i][-1] = random.randint(0, 1)



sr = 0 
k = 0
for b in a:
    if b[-1] == 1:
        sr = sum(b) / m
        k = k + 1

if k > 0:
    print("среднее арифметическое:", sr / k)
else:
    print("строк с последним элементом 1 нет")








