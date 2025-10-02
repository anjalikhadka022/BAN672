# -*- coding: utf-8 -*-
"""
Created on Thu Oct  2 06:42:22 2025

@author: anjal
"""

import pandas as pd
import matplotlib.pyplot as plt

# Load the data
file_path = "./car_prices.csv"
car_data = pd.read_csv(file_path)

# Ensure state codes are strings and uppercase
car_data["state"] = car_data["state"].astype(str).str.upper()

# Keep only rows where state has exactly 2 characters
car_data = car_data[car_data["state"].str.len() == 2]

# List of Canadian provinces/territories
canadian_provinces = [
    "AB","BC","MB","NB","NL","NS","NT","NU","ON","PE","QC","SK","YT"
]

# Keep only US states (exclude Canada)
us_data = car_data[~car_data["state"].isin(canadian_provinces)].copy()

# --- Define body type categories ---
def categorize_body(body):
    body = str(body).lower()
    if "sedan" in body:
        return "Sedan"
    elif "suv" in body:
        return "SUV"
    elif "truck" in body or "pickup" in body:
        return "Truck"
    elif "van" in body or "minivan" in body:
        return "Van"
    else:
        return "Other"

us_data["car_type"] = us_data["body"].apply(categorize_body)

# Create make+model+type label
us_data["make_model"] = us_data["make"] + " " + us_data["model"] + " (" + us_data["car_type"] + ")"

# Count cars by state and model
state_popularity = (
    us_data.groupby(["state", "make_model"])
    .size()
    .reset_index(name="count")
)

# Get the most popular car per state
most_popular_by_state = state_popularity.loc[state_popularity.groupby("state")["count"].idxmax()]

# Sort by state alphabetically
most_popular_by_state = most_popular_by_state.sort_values("state")

# --- Bar chart ---
plt.figure(figsize=(18, 9))
bars = plt.bar(most_popular_by_state["state"], most_popular_by_state["count"], color="skyblue", edgecolor="black")

# Add labels (car make+model + type) on each bar
for bar, (_, row) in zip(bars, most_popular_by_state.iterrows()):
    plt.text(
        bar.get_x() + bar.get_width()/2,
        bar.get_height(),
        row["make_model"],
        ha="center",
        va="bottom",
        fontsize=10,     # 🔥 increased font size for car labels
        rotation=90
    )

plt.xticks(rotation=90, fontsize=10)  # bigger x-axis labels
plt.yticks(fontsize=10)  # bigger y-axis labels
plt.title("Most Popular Car by US State (with Car Type)", fontsize=14)
plt.xlabel("State", fontsize=12)
plt.ylabel("Number of Sales", fontsize=12)
plt.tight_layout()
plt.show()

# Show sample rows
print(most_popular_by_state.head())
