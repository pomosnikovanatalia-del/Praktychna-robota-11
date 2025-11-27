import pandas as pd

magazines = {
    "Forbes": {"ціна": 120, "тираж": 8500},
    "National Geographic": {"ціна": 150, "тираж": 12000},
    "Vogue": {"ціна": 100, "тираж": 9500},
    "Time": {"ціна": 130, "тираж": 15000},
    "Cosmopolitan": {"ціна": 90, "тираж": 7000}
}

# Перетворюємо у DataFrame
df = pd.DataFrame.from_dict(magazines, orient="index").reset_index()
df = df.rename(columns={"index": "назва"})

print("Початоковий Dataframe")
print(df, "\n")

# Перші 3 рядки
print("Перші 3 рядки")
print(df.head(3), "\n")

# Типи даних
print("Типи даних")
print(df.dtypes, "\n")

# Розмірність таблиці
print("Розмірність DataFrame")
print(df.shape, "\n")

# Описова статистика
print("Описова статистика")
print(df.describe(), "\n")

# Загальна вартість
df["загальна_вартість"] = df["ціна"] * df["тираж"]
print("DataFrame із новим стовпцем")
print(df, "\n")

# Фільтрація
filtered = df[df["ціна"] > 100]
print("Журнали з ціною понад 100 грн")
print(filtered, "\n")

# Сортування за спаданням ціни
sorted_df = df.sort_values(by="ціна", ascending=False)
print("Сортування за спаданням ціни")
print(sorted_df, "\n")

# Групування
df["категорія"] = ["Бізнес", "Наука", "Мода", "Новини", "Мода"]

grouped = df.groupby("категорія")["ціна"].mean()
print("Середня ціна по категоріях")
print(grouped, "\n")

# Максимальна сума продажів у категорії
agg_sales = df.groupby("категорія")["загальна_вартість"].max()
print("Максимальна сума продажів у кожній категорії")
print(agg_sales, "\n")

# Кількість унікальних журналів
print("Кількість унікальних журналів")
print(df["назва"].nunique())
