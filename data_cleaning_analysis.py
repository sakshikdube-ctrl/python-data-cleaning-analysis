import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
df=pd.read_csv("sales_data.csv")
print("Original dataset: ")
print(df.head())

print("\nDataset Information:")
print(df.info())

print("\nMissing values:")
print(df.isnull().sum())
## Remove duplicates
df.drop_duplicates(inplace=True)

## Handle missing values
df["Quantity"]=df["Quantity"].fillna(df["Quantity"].median())
df["Price"]=df["Price"].fillna(df["Price"].median())

## convert data column
df["TotalSales"]=df["Quantity"]*df["Price"]

## cleaned dataset
print("\nCleaned dataset: ")
print(df.head())
print("\nSummary Statistics:")
print(df.describe())

## sales by product
product_sales=df.groupby("Product")["TotalSales"].sum()

print("\nSales by product:")
print(product_sales)

## sales by region
region_sales=df.groupby("Region")["TotalSales"].sum()

print("\nSales by region:")
print(product_sales)

## visualization
product_sales.plot(kind="bar",title="Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.show()
from pathlib import Path

output_path = Path(__file__).resolve().parent / "cleaned_sales_data.csv"

df.to_csv(output_path, index=False)

print("File exists:", output_path.exists())
print("Saved at:", output_path)
print("Project folder:", Path(__file__).resolve().parent)