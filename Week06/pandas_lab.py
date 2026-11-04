import pandas as pd
students = pd.read_csv("Week06/data/raw/students_messy.csv", na_values=["","missing","N/A","-"])
print(students.head())
print(students.tail())
print(students.columns.tolist())

rows,columns=students.shape
print(f"Rows : {rows}\ncolumns: {columns}")

print(students.info())
print(students.describe(include="all"))
print("Missing count: \n",students.isna().sum())
print("Exact duplicates: ",students.duplicated().sum())
print()
print(students.loc[0,["program","city"]])