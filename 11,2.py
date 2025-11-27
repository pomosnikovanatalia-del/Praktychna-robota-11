import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("comptage_velo_2018.csv", encoding="utf-8")

print("Колонки CSV:")
print(df.columns)

# Колонки з даними велолічильників
bike_columns = df.columns[2:]

# Загальна кількість велосипедистів за рік
total_cyclists = df[bike_columns].sum().sum()
print(f"\nЗагальна кількість велосипедистів за 2018 рік: {total_cyclists}")

# Кількість велосипедистів на кожній велодоріжці
cyclists_by_path = df[bike_columns].sum()
print("\nКількість велосипедистів на кожній велодоріжці за рік:")
print(cyclists_by_path.sort_values(ascending=False))

# Колонка 'Місяць'
df["Date"] = pd.to_datetime(df["Date"], dayfirst=True)
df["Місяць"] = df["Date"].dt.month

# Топ-3 велодоріжки
top3_paths = cyclists_by_path.sort_values(ascending=False).head(3).index.tolist()
print(f"\nТоп-3 велодоріжки за популярністю: {top3_paths}")

# Найпопулярніший місяць на кожній з топ-3
for path in top3_paths:
    monthly_sum = df.groupby("Місяць")[path].sum()
    most_popular_month = monthly_sum.idxmax()
    print(f"Найпопулярніший місяць на '{path}': {most_popular_month} ({monthly_sum.max()} велосипедистів)")

# Графік для найпопулярнішої велодоріжки
path_to_plot = top3_paths[0]
monthly_data = df.groupby("Місяць")[path_to_plot].sum()

plt.figure(figsize=(10, 6))
monthly_data.plot(kind="bar")
plt.title(f'Завантаженість велодоріжки "{path_to_plot}" по місяцях у 2018 році')
plt.xlabel("Місяць")
plt.ylabel("Кількість велосипедистів")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()
