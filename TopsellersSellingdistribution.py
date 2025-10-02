# -*- coding: utf-8 -*-
"""
Created on Tue Sep 30 22:38:58 2025

@author: anjal
"""
# Pick the top 10 sellers by number of cars sold
# Show the distribution of selling price of cars by each seller

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load data
file_path = "./car_prices.csv"
car_data = pd.read_csv(file_path)

# Drop rows with missing seller or selling price
car_data = car_data.dropna(subset=["seller", "sellingprice"]).copy()

# Find top 10 sellers by number of cars sold
top10_sellers = (
    car_data["seller"].value_counts()
    .head(10)
    .index
)

# Filter dataset to only those sellers
subset = car_data[car_data["seller"].isin(top10_sellers)]

# Plot boxplot of selling price per seller
plt.figure(figsize=(14,7))
sns.boxplot(data=subset, x="seller", y="sellingprice")
plt.xticks(rotation=90)
plt.title("Selling Price Distribution by Seller (Top 10 Sellers)")
plt.xlabel("Seller")
plt.ylabel("Selling Price (USD)")
plt.tight_layout()
plt.show()
