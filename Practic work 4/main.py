import csv
import os


data_csv=[
    ['Животное','Среда обитания'],
    ['Медведь','Лес'],
    ['Дельфин','Океан'],
    ['Верблюд','Пустыня'],
    ['Енот','Лес']
]

with open('animals.csv', 'w', encoding='utf-8', newline='') as file:
    writer=csv.writer(file)
    writer.writerows(data_csv)

with open('animals.csv', 'r', encoding='utf-8', newline='') as file:
    reader=csv.DictReader(file)
    for row in reader:
        if row['Среда обитания'] == 'Лес':
            print(f'Животное: {row['Животное']}, Среда обитания: {row['Среда обитания']}')


employees = [
{'Имя': 'Кирилл', 'Возраст': 35, 'Город': 'Москва', 'Должность': 'Директор'},
{'Имя': 'Ксюша', 'Возраст': 26, 'Город': 'Питер', 'Должность': 'Рэкетир'},
{'Имя': 'Саша', 'Возраст': 34, 'Город': 'Чехов', 'Должность': 'Бизнес-вумен'}
]

fieldname=['Имя', 'Возраст', 'Город', 'Должность']

FILE='csv_file'

with open('csv_file', 'w', encoding='utf-8', newline='') as file:
    writer=csv.DictWriter(file, fieldnames=fieldname)
    writer.writeheader()
    writer.writerows(employees)

if not os.path.exists(FILE):
    print("Файл не найден.")
else:
    with open('csv_file', 'r', encoding='utf-8', newline='') as file:
        reader=csv.DictReader(file)
        for row in reader:
            try:
                if int(row['Возраст']) > 30:
                    print(f'Имя: {row['Имя']}')
            except (ValueError, KeyError):
                continue