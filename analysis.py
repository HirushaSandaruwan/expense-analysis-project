import pandas as pd

df = pd.read_csv("expenses.csv")

# Identifying Data
print(df.head())
print(df.info())

#Total spending
total = df["amount"].sum()
print("Total spending: ", total)

#Spending by category
category_total = df.groupby("category")["amount"].sum().sort_values(ascending=False)
print("\nSpending by Category:\n ", category_total)

#Time analysis
df["date"] = pd.to_datetime(df["date"])
#Monthly Spending
monthly = df.groupby(df["date"].dt.to_period("M"))["amount"].sum()
print("\nMonthly spending:\n ", monthly)

#Highets expense
max_expense = df.loc[df["amount"].idxmax()]
print("\nHighest expense:\n ", max_expense)

#Average spending
avg = df["amount"].mean()
print("\nAverage spending:\n", avg)

