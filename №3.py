from gettext import install
import pandas as pd
import matplotlib.pyplot as plt

data = {
    'Товар': ['Яблоки', 'Бананы', 'Груши', 'Бананы', 'Апельсины', 'Персики'],
    'Цена': [100, 80, None, 85, 120, 200],
    'Количество': [50, 100, 30, 0, 80, 1500]
}
df = pd.DataFrame(data)

df['Цена'] = df['Цена'].fillna(df['Цена'].median())

df = df[(df['Количество'] >= 1) & (df['Количество'] <= 1000)]

df['Общая_стоимость'] = df['Цена'] * df['Количество']

grouped = df.groupby('Товар')['Общая_стоимость'].sum()
grouped.plot(kind='bar', title='Выручка по товарам')
plt.ylabel('Выручка')
plt.show()

print("Итоговые данные:")
print(df)