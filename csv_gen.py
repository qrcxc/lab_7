import csv
import random
from faker import Faker

fake = Faker(locale='uk_UA')

# Списки по батькові (по 20 шт)
male_patronymics = [
    "Олександрович", "Іванович", "Петрович", "Миколайович", "Васильович",
    "Григорович", "Дмитрович", "Андрійович", "Сергійович", "Михайлович",
    "Віталійович", "Ігорович", "Юрійович", "Анатолійович", "Степанович",
    "Богданович", "Євгенович", "Олегович", "Романович", "Володимирович"
]

female_patronymics = [
    "Олександрівна", "Іванівна", "Петрівна", "Миколаївна", "Василівна",
    "Григорівна", "Дмитрівна", "Андріївна", "Сергіївна", "Михайлівна",
    "Віталіївна", "Ігорівна", "Юріївна", "Анатоліївна", "Степанівна",
    "Богданівна", "Євгенівна", "Олегівна", "Романівна", "Володимирівна"
]

def generate_employees():
    data = []
    # 40% жінок (200), 60% чоловіків (300)
    genders = ['Жіноча'] * 200 + ['Чоловіча'] * 300
    random.shuffle(genders)

    for gender in genders:
        if gender == 'Чоловіча':
            first = fake.first_name_male()
            last = fake.last_name_male()
            middle = random.choice(male_patronymics)
        else:
            first = fake.first_name_female()
            last = fake.last_name_female()
            middle = random.choice(female_patronymics)
            
        # Дата від 1946 до 2011
        birth_date = fake.date_of_birth(minimum_age=13, maximum_age=78)
        
        data.append([
            last, first, middle, gender, birth_date,
            fake.job(), fake.city(), fake.address().replace('\n', ' '), 
            fake.phone_number(), fake.email()
        ])
    return data

try:
    with open("employees.csv", mode='w', encoding='utf-8', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(["Прізвище", "Ім’я", "По батькові", "Стать", "Дата народження", 
                         "Посада", "Місто проживання", "Адреса проживання", "Телефон", "E-mail"])
        writer.writerows(generate_employees())
    print("CSV файл 'employees.csv' успішно створено.")
except Exception as e:
    print(f"Помилка при створенні CSV: {e}")