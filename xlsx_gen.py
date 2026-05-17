import pandas as pd
from datetime import date
import os

def calculate_age(born):
    today = date.today()
    return today.year - born.year - ((today.month, today.day) < (born.month, born.day))

def create_xlsx():
    csv_path = "employees.csv"
    xlsx_path = "employees.xlsx"

    if not os.path.exists(csv_path):
        print("Повідомлення про відсутність файлу CSV.")
        return

    try:
        df = pd.read_csv(csv_path)
        df['Дата народження'] = pd.to_datetime(df['Дата народження'])
        df['Вік'] = df['Дата народження'].apply(lambda x: calculate_age(x.date()))

        with pd.ExcelWriter(xlsx_path, engine='openpyxl') as writer:
            # Аркуш "all" (без колонки Вік)
            df.drop(columns=['Вік']).to_excel(writer, sheet_name='all', index=False)
            
            # Категорії
            categories = {
                'younger_18': df[df['Вік'] < 18],
                '18-45': df[(df['Вік'] >= 18) & (df['Вік'] <= 45)],
                '45-70': df[(df['Вік'] > 45) & (df['Вік'] <= 70)],
                'older_70': df[df['Вік'] > 70]
            }

            for name, filtered_df in categories.items():
                temp_df = filtered_df.copy()
                temp_df.insert(0, '№', range(1, len(temp_df) + 1))
                temp_df.to_excel(writer, sheet_name=name, index=False)

        print("Ok")
    except Exception as e:
        print(f"Повідомлення про неможливість створення XLSX файлу: {e}")

if __name__ == "__main__":
    create_xlsx()