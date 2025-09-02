import pandas as pd

df = pd.read_csv(r'C:\Users\Пользователь\Desktop\Аналитик данных 1\[SW.BAND] 2 МОДУЛЬ PYTHON\[SW.BAND] Ноутбуки и датасеты\2_taxi_nyc.csv',
                 encoding='windows-1251', sep=';')

# Разбиваю изначальный столбец на 14 столбцов
df_split = (df['pickup_dt,pickup_month,borough,pickups,hday,spd,vsb,temp,dewp,slp,pcp 01,pcp 06,pcp 24,sd']
            .str
            .split(',', expand=True))

# Даю имена новым столбцам
df_split.columns = ['pickup_dt', 'pickup_month', 'borough', 'pickups', 'hday', 'spd', 'vsb', 'temp', 'dewp', 'slp', 'pcp_01', 'pcp_06', 'pcp_24', 'sd']

# Удаляю изначальный столбец и добавляю новые
df = df.drop(columns=['pickup_dt,pickup_month,borough,pickups,hday,spd,vsb,temp,dewp,slp,pcp 01,pcp 06,pcp 24,sd'])
df = pd.concat([df, df_split], axis=1)

df.info()

manhattan_count = df.query("borough == 'Manhattan'").shape[0]
print(manhattan_count)
print(df['borough'].value_counts())


df['pickups'] = pd.to_numeric(df['pickups'], errors='coerce') # привели к числовому формату столбец
pickups_sum = (df.groupby('borough')['pickups']
               .sum()) # посчитал общее количество поездок
print(pickups_sum)

top_borough = (pickups_sum
               .idxmax())
max_pickups = (pickups_sum
               .max())

print(f"Больше всего поездок совершено из района {top_borough} ({max_pickups} поездок).")

min_pickups = (pickups_sum
               .idxmin())
print(min_pickups)

avg_pickups = (df.groupby(['borough', 'hday'])['pickups']
               .mean()
               .reset_index())
print(avg_pickups)

pickups_by_mon_bor = (df.groupby(['pickup_month', 'borough'])['pickups']
                      .sum()
                      .reset_index()
                      .sort_values('pickups', ascending=False))
print(pickups_by_mon_bor.head())



df['temp'] = pd.to_numeric(df['temp'], errors='coerce')

# функция перевода температуры
def temp_to_celsius(fahrenheit_col):
    return (fahrenheit_col - 32) * 5.0 / 9.0

# применим к колонке temp
df['temp_c'] = temp_to_celsius(df['temp'])

print(df[['temp', 'temp_c']].head())
