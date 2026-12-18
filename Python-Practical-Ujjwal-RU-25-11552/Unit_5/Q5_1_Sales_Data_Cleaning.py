# Name: Ujjwal Kumar
# Roll No: RU-25-11552
# Unit: 5
# Question No: 5.1

# Sales data cleaning, aggregation and analysis with Pandas
import pandas as pd

data = [
    [1001, "2026-01-01", "North", "Electronics", "Mouse", 3, 500],
    [1002, "2026-01-02", "South", "Furniture", "Chair", 2, 2500],
    [1003, "2026-01-03", "East", "Electronics", "Keyboard", 4, 900],
    [1004, "2026-01-04", "West", "Stationery", "Notebook", 10, 50],
    [1005, "2026-01-05", "North", "Furniture", "Table", 1, 6000],
    [1006, "2026-01-06", "South", "Electronics", "Monitor", 2, 8000],
    [1007, "2026-01-07", "East", "Stationery", "Pen", 20, 15],
    [1008, "2026-01-08", "West", "Furniture", "Shelf", 2, 1800],
    [1009, "2026-01-09", "North", "Electronics", "Webcam", 2, 1500],
    [1010, "2026-01-10", "South", "Stationery", "File", 5, 40],
    [1011, "2026-01-11", "East", "Furniture", "Desk", 1, 4500],
    [1012, "2026-01-12", "West", "Electronics", "Speaker", 3, 1200],
    [1013, "2026-01-13", "North", "Stationery", "Marker", 8, 30],
    [1014, "2026-01-14", "South", "Electronics", "USB", None, 600],
    [1015, "2026-01-15", "East", "Furniture", "Cabinet", 1, None],
    [1016, "2026-01-16", "West", "Stationery", "Paper", 6, 100],
    [1001, "2026-01-01", "North", "Electronics", "Mouse", 3, 500],
    [1002, "2026-01-02", "South", "Furniture", "Chair", 2, 2500]
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)

print("Original rows:", len(df))
df = df.drop_duplicates().copy()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])

# Series arithmetic creates Total_Sales
units = df["Units_Sold"]
price = df["Unit_Price"]
df["Total_Sales"] = units * price

print("\nCleaned data:")
print(df.to_string(index=False))
print("\nRows with sales above 1000 using loc:")
print(df.loc[df["Total_Sales"] > 1000, ["Order_ID", "Product", "Total_Sales"]])
print("\nFirst five rows using iloc:")
print(df.iloc[:5])
print("\nGrouped by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nGrouped by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescription:")
print(df.describe(include="all"))
df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")
