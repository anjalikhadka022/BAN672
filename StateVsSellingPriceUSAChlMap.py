import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px

# Load dataset
file_path = "car_prices.csv"   # update path if needed
df = pd.read_csv(file_path)

# Keep only 2-letter strings for state and convert to uppercase
df = df[df['state'].str.len() == 2].copy()
df['state'] = df['state'].str.upper()

# Exclude Canadian provinces
canadian_provinces = {"AB", "BC", "MB", "NB", "NL", "NS", "NT", "NU",
                      "ON", "PE", "QC", "SK", "YT"}  # use set for faster lookup
df = df[~df['state'].isin(canadian_provinces)]

# Prepare data: drop missing prices
df_state_price = df[['state', 'sellingprice']].dropna()

# Compute average price per state
avg_price_state = df_state_price.groupby('state', as_index=False)['sellingprice'].mean()

# --- 1. Choropleth Map ---
fig_map = px.choropleth(
    avg_price_state,
    locations='state',
    locationmode='USA-states',
    color='sellingprice',
    scope="usa",
    color_continuous_scale="Viridis",
    title="Average Car Selling Price by State (US Only)"
)

# Show and save
fig_map.show()
# Optional: comment out write_image if you don't need it
# fig_map.write_image("avg_car_price_by_state.png")
fig_map.write_html("avg_car_price_by_state.html")  

# --- 2. Boxplot ---
plt.figure(figsize=(16, 6))
sns.boxplot(x="state", y="sellingprice", data=df_state_price, showfliers=False)
plt.xticks(rotation=90)
plt.title("Distribution of Car Selling Prices by State (US Only)")
plt.ylabel("Selling Price")
plt.xlabel("State")
plt.tight_layout()
plt.savefig("car_price_boxplot_by_state.png", dpi=300, bbox_inches="tight")
plt.show()
