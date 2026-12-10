import pandas as pd
import os

# 1. Чтение данных команды 8
csv_path = "course_pack/team8_cards.csv"
df = pd.read_csv(csv_path)

# 2. Формирование таблицы Markdown для README
markdown_table = "| EntityId | Actual (y_true) | Predicted Proba | Outcome | Flag |\n"
markdown_table += "| :--- | :---: | :---: | :---: | :---: |\n"

for index, row in df.iterrows():
    markdown_table += f"| {row['EntityId']} | {row['y_true']} | {row['proba']:.5f} | {row['outcome']} | {row['flag']} |\n"

# 3. Сохранение таблицы в файл
output_path = "team8_summary_table.md"
with open(output_path, "w", encoding="utf-8") as f:
    f.write(markdown_table)

print(f"✅ Таблица для README успешно создана: {output_path}")
print(markdown_table)