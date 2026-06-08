import pandas as pd
import os

os.makedirs("data", exist_ok=True)

# Load raw dataset
df = pd.read_csv("data/raw_dataset.csv")

print("Columns:")
print(df.columns)

# Chỉ lấy 500 dòng đầu
df = df.head(500)

# =========================
# CLEAN PRICE
# =========================

df["discounted_price"] = (
    df["discounted_price"]
    .astype(str)
    .str.replace("₹", "", regex=False)
    .str.replace(",", "", regex=False)
)

# Convert numeric
df["discounted_price"] = pd.to_numeric(
    df["discounted_price"],
    errors="coerce"
)

# Rating
df["rating"] = pd.to_numeric(
    df["rating"],
    errors="coerce"
)

# Remove invalid rows
df = df.dropna(subset=["discounted_price", "rating"])

# Rename
df = df.rename(columns={
    "discounted_price": "price"
})

# Normalize X
df["x"] = (
    (df["price"] - df["price"].min()) /
    (df["price"].max() - df["price"].min())
)*100

# Normalize Y
df["y"] = (
    (df["rating"] - df["rating"].min()) /
    (df["rating"].max() - df["rating"].min())
)*100

# Product IDs
df["product_id"] = [
    f"P{i:04d}"
    for i in range(1, len(df) + 1)
]

# Save
df.to_csv("data/can_data.csv", index=False)

print("✅ Dataset converted successfully")
print(df[["product_id", "price", "rating", "x", "y"]].head())
print(f"Total records: {len(df)}")
