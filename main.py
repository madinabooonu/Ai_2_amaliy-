import pandas as pd
import numpy as np

# 1. CSV faylni yuklash
df = pd.read_csv("13.csv")

# 2. Ustunlarni chiqarish
print("Ustunlar ro‘yxati:")
print(df.columns)

# 3. GroupBy (misol uchun birinchi ustun bo‘yicha)
first_column = df.columns[0]
grouped = df.groupby(first_column)

print("\nGroupBy natijasi:")
print(grouped.size())

# 4. Sonli ustunlarni ajratish
numeric_columns = df.select_dtypes(include=[np.number])

# 5. O‘rtacha qiymatni hisoblash
mean_values = numeric_columns.mean()

print("\nSonli ustunlarning o‘rtacha qiymati:")
print(mean_values)
