import pandas as pd

print("🚀 Создаю файл с данными Титаника...")

# Данные Титаника прямо в коде (первые 5 строк для примера)
data = {
    'passenger_id': [1, 2, 3, 4, 5],
    'survived': [0, 1, 1, 1, 0],
    'pclass': [3, 1, 3, 1, 3],
    'name': ['Braund, Mr. Owen Harris', 'Cumings, Mrs. John Bradley', 'Heikkinen, Miss. Laina', 'Futrelle, Mrs. Jacques Heath', 'Allen, Mr. William Henry'],
    'sex': ['male', 'female', 'female', 'female', 'male'],
    'age': [22, 38, 26, 35, 35],
    'sibsp': [1, 1, 0, 1, 0],
    'parch': [0, 0, 0, 0, 0],
    'fare': [7.25, 71.2833, 7.925, 53.1, 8.05],
    'embarked': ['S', 'C', 'S', 'S', 'S']
}

df = pd.DataFrame(data)

# Сохраняем в CSV
df.to_csv('titanic.csv', index=False)
print("✅ Файл titanic.csv создан!")

# Показываем, что внутри
print("\n👀 Первые 5 строк:")
print(df)

print("\n💾 Теперь можно работать с данными!")