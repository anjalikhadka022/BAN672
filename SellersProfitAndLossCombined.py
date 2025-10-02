# -*- coding: utf-8 -*-
"""
Created on Tue Sep 30 22:07:45 2025

@author: anjal
"""

import pandas as pd
import matplotlib.pyplot as plt

# Load data
file_path = "./car_prices.csv"
car_data = pd.read_csv(file_path)

# Ensure valid numeric columns
car_data = car_data.dropna(subset=["sellingprice", "mmr", "seller"]).copy()

# Calculate profit/loss per row
car_data["profit_loss"] = car_data["sellingprice"] - car_data["mmr"]

# Group by seller and sum profit/loss
seller_profit = (
    car_data.groupby("seller", dropna=False)["profit_loss"]
    .sum()
    .reset_index()
    .sort_values("profit_loss", ascending=True)  # sort by profit
)

# --- Top 10 and Bottom 10 Sellers ---
top10 = seller_profit.sort_values("profit_loss", ascending=False).head(10)
bottom10 = seller_profit.sort_values("profit_loss", ascending=True).head(10)

combined = pd.concat([top10, bottom10])

plt.figure(figsize=(16, 8))
bars = plt.bar(combined["seller"], combined["profit_loss"], edgecolor="black")

# Color bars: green for top10, red for bottom10
for bar, (idx, row) in zip(bars, combined.iterrows()):
    if row["seller"] in top10["seller"].values:
        color = "green"
    else:
        color = "red"
    bar.set_color(color)

    # Label placement
    plt.text(
        bar.get_x() + bar.get_width()/2,
        row["profit_loss"],
        f"{row['profit_loss']:,.0f}",
        ha="center",
        va="bottom" if row["profit_loss"] >= 0 else "top",
        fontsize=8,
        rotation=90
    )

plt.axhline(0, color="black", linewidth=1)
plt.xticks(rotation=90)
plt.title("Top 10 (Green) and Bottom 10 (Red) Sellers by Total Profit/Loss wrt MMR")
plt.xlabel("Seller")
plt.ylabel("Total Profit/Loss (USD)")
plt.tight_layout()
plt.show()
