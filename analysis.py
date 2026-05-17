import pandas as pd
import matplotlib.pyplot as plt
import os
from datetime import date

def calculate_age(born):
    today = date.today()
    return today.year - born.year - ((today.month, today.day) < (born.month, born.day))

def analyze():
    filename = "employees.csv"
    if not os.path.exists(filename):
        print("Повідомлення про відсутність файлу CSV.")
        return

    try:
        df = pd.read_csv(filename)
        df['Дата народження'] = pd.to_datetime(df['Дата народження'])
        df['Вік'] = df['Дата народження'].apply(lambda x: calculate_age(x.date()))
        print("Ok")

        # 1. Стать
        g_counts = df['Стать'].value_counts()
        print("\nСтатистика за статтю:\n", g_counts)
        g_counts.plot(kind='pie', autopct='%1.1f%%', title='Розподіл за статтю')
        plt.show()

        # 2. Категорії
        def get_cat(v):
            if v < 18: return "younger_18"
            if 18 <= v <= 45: return "18-45"
            if 45 < v <= 70: return "45-70"
            return "older_70"
        
        df['Категорія'] = df['Вік'].apply(get_cat)
        c_counts = df['Категорія'].value_counts()
        print("\nСтатистика за віком:\n", c_counts)
        c_counts.plot(kind='bar', color='skyblue', title='Вікові категорії')
        plt.show()

        # 3. Стать + Категорії
        pivot = pd.crosstab(df['Категорія'], df['Стать'])
        print("\nСтать у кожній категорії:\n", pivot)
        pivot.plot(kind='bar', stacked=False, title='Стать за категоріями')
        plt.show()

    except Exception as e:
        print(f"Помилка аналізу: {e}")

if __name__ == "__main__":
    analyze()