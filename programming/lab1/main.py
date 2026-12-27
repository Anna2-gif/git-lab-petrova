## номер 1

try:
    with open("text16.txt", "r") as f:
        s = f.read()
        
    while '  ' in s:
        s = s.replace('  ', ' ')

    with open("result16.txt", "w") as f:
        f.write(s)
    print('Готово')
except FileNotFoundError:
    print('Не удается найти файл')
except PermissionError:
    print('Нет разрешения доступа')


## номер 2
try:
    with open("text16_2.txt", "r") as f:
        text = f.read()
except FileNotFoundError:
    print("Ошибка: файл text16_2.txt не найден!")
    exit()

result = []  #Список уникальных символов
for sim in text:
    if sim not in result:      # если символа ещё не было
        result.append(sim)     # добавляем его
        

with open("symbols.txt", "w") as f:  #результат в новый файл (по одному символу в строке)
    for sim in result:
        f.write(sim + "\n")

print("Готово. Найдено символов:", len(result))
print("Результат записан в файл symbols.txt")

