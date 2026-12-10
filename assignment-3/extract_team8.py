import pandas as pd
import os

# 1. Чтение исходного файла Excel с карточками
excel_path = "3.7_Пр_cards_practice.xlsx"
df = pd.read_excel(excel_path)

# 2. Фильтрация данных: оставляем только карточки для команды №8
team_8_df = df[df['team'] == 8].copy()

# Вывод карточек команды в консоль для проверки
print("Карточки вашей команды (№8):")
print(team_8_df[['EntityId', 'y_true', 'proba', 'outcome', 'flag']])

# 3. Сохранение отфильтрованных данных в папку course_pack
output_path = "course_pack/team8_cards.csv"
team_8_df.to_csv(output_path, index=False)
print(f"\n✅ Данные команды 8 успешно сохранены в {output_path}.")