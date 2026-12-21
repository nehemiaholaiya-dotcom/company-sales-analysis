"""Reproduces the headline figures in the README.

Put the dataset in a data/ folder (for example data/sales.sav, or a CSV export of it),
then run:  python analysis.py data/sales.sav
Needs: pip install pandas pyreadstat
"""
import sys
import pandas as pd

path = sys.argv[1] if len(sys.argv) > 1 else "data/sales.sav"
df = pd.read_spss(path) if path.endswith(".sav") else pd.read_csv(path)

# Dates are stored as Excel serial numbers
df["Date"] = pd.to_datetime(df["Date"], unit="D", origin="1899-12-30")
df["Year"] = df["Date"].dt.year
df["Discount"] = 1 - df["Revenue_After_Discount"] / df["Revenue_Before_Discount"]

print("Records:", len(df))
print("Total revenue after discount: {:,.0f}".format(df["Revenue_After_Discount"].sum()))
print("Total profit: {:,.0f}".format(df["Profit"].sum()))

yearly = df.groupby("Year")["Revenue_After_Discount"].sum()
print("\nRevenue by year\n", yearly.round(0))
print("Year-on-year change\n", (yearly.pct_change() * 100).round(1))

by_product = (df.groupby("Product")[["Revenue_After_Discount", "Profit"]].sum()
                .sort_values("Profit", ascending=False))
print("\nProducts ranked by profit\n", by_product.round(0))

print("\nShare of orders discounted: {:.1%}".format((df["Discount"] > 0).mean()))
print("Average discount: {:.1%}".format(df["Discount"].mean()))
print("Correlation, customer rating vs profit: {:.3f}".format(df["Customer_Rating"].corr(df["Profit"])))
