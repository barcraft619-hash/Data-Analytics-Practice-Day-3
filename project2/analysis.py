
import pandas as pd
import matplotlib.pyplot as plt

# 1. Загрузка данных
df = pd.read_csv("data/sales.csv")

df["date"] = pd.to_datetime(df["date"])
df["revenue"] = df["price"] * df["quantity"]

print("=== ИССЛЕДОВАНИЕ ДАННЫХ ===")

# 2. Проверка пропусков
print("\nПропуски:")
print(df.isnull().sum())

# 3. Проверка дубликатов
print("\nКоличество дубликатов:")
print(df.duplicated().sum())

# 4. Основные статистические показатели
print("\nСредняя цена:", df["price"].mean())
print("Медианная цена:", df["price"].median())

# 5. Поиск выбросов методом IQR
Q1 = df["quantity"].quantile(0.25)
Q3 = df["quantity"].quantile(0.75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

outliers = df[
    (df["quantity"] < lower) |
    (df["quantity"] > upper)
]

print("\nВыбросы:")
print(outliers)

# 6. Влияние выбросов
clean_df = df[
    (df["quantity"] >= lower) &
    (df["quantity"] <= upper)
]

print("\nСредняя цена до очистки:", df["price"].mean())
print("Средняя цена после очистки:", clean_df["price"].mean())

print("\nСредняя выручка до очистки:", df["revenue"].mean())
print("Средняя выручка после очистки:", clean_df["revenue"].mean())

# 7. График выручки по датам
daily_revenue = df.groupby("date")["revenue"].sum()

plt.figure(figsize=(12, 6))
daily_revenue.plot(marker="o", color="blue")

plt.title("Динамика выручки по датам")
plt.xlabel("Дата")
plt.ylabel("Выручка")
plt.xticks(rotation=45)
plt.grid(True)
plt.tight_layout()

plt.savefig("sales_dynamics.png")
plt.show()

# 8. Сохранение очищенной базы
clean_df.to_csv("data/sales_clean.csv", index=False)

print("\nАнализ завершён!")
