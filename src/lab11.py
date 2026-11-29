import pandas as pd
import os
# Завдання для всіх варіантів
# 1. Завантажити дані з файлу data/sales_data.csv у DataFrame.
# 2. Вивести перші 5 рядків DataFrame, отримати загальну інформацію про нього та статистичні характеристики числових стовпців.

# Ваш код починається тут

# 1. Завантаження даних
script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, "..", "data", "sales_data.csv")
file_path = os.path.normpath(file_path)

df = pd.read_csv(file_path, parse_dates=['date'])

# 2. Первинний аналіз даних
print("Перші 5 рядків:")
print(df.head())

print("\nОстанній рядок")
print(df[-1:])

print("\nЗагальна інформація:")
df.info()

print("\nСтатистичні характеристики:")
print(df.describe())


filtered_df = df[(df['quantity'] % 2 == 0)]

print("\nВідфільтровані дані:")
print(filtered_df)


sorted_df = filtered_df.sort_values(by=['store_id', 'product_id'], ascending=[True, False])

print("\nВідсортовані дані:")
print(sorted_df)


grouped_df = sorted_df.groupby('date').agg(
    median_price=('price', 'median'),
    unique_stores=('store_id', 'unique')
).reset_index()

print("\nЗгруповані дані:")
print(grouped_df)


add_df = sorted_df.copy()
add_df['price'] = add_df.groupby(['store_id', 'product_id'])['price'].transform('mean')
add_df['price_rank'] = add_df.groupby('store_id')['price'].rank(method='min')

print("\nДані з новим стовпцем total_amount:")
print(add_df)

df_after_drop = add_df.drop(columns=['order_id', 'price', 'quantity'])

print("\nДані після видалення стовпців:")
print(df_after_drop)

# df_after_drop['price_rank'] = df_after_drop.groupby('store_id')['price_rank'].transform(lambda x: x.fillna(x.mean()))
print("\nДані після заповнення пропущених значень: ")
print(df_after_drop)

pivot_table = df_after_drop.pivot_table(
    index='date',
    columns='store_id',
    values='price_rank',
    aggfunc='min'
)

print("\nЗведена таблиця:")
print(pivot_table)