import pandas as pd
import numpy as np
data = {
    "Id": [1, 2, 3, 4],
    "Name": ["Pankaj", "Meghna", "David", "Lisa"],
    "Role": ["CEO", np.nan, np.nan, np.nan],
    "Salary": [100, 200, np.nan, np.nan]
}
df = pd.DataFrame(data)
print("Original DataFrame:")
print(df)
print("\nFirst 2 rows:")
print(df.head(2))
print("\nLast 2 rows:")
print(df.tail(2))
print("\nTotal Null Values:")
print(df.isnull().sum().sum())
print("\nDataFrame Information:")
df.info()
df_rows = df.dropna()
print("\nDataFrame after dropping rows with null values:")
print(df_rows)
df_cols = df.dropna(axis=1)
print("\nDataFrame after dropping columns with null values:")
print(df_cols)
df_salary = df.copy()
df_salary["Salary"] = df_salary["Salary"].fillna(300)
print("\nAfter filling Salary null values with 300:")
print(df_salary)
df_role = df_salary.copy()
df_role["Role"] = df_role["Role"].fillna("CEO")
print("\nAfter filling Role null values with CEO:")
print(df_role)