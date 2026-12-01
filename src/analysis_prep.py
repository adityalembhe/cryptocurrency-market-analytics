import pandas as pd


# -----------------------------------
# 1. Load historical data
# -----------------------------------

input_file = "data/processed/crypto_cleaned.csv"

df = pd.read_csv(input_file)

print("Historical data shape:")
print(df.shape)

print("\nHistorical data columns:")
print(df.columns.tolist())

# -----------------------------------
# 2. Convert timestamp columns
# -----------------------------------

timestamp_columns = [
    "ath_date",
    "atl_date",
    "last_updated",
    "extracted_at"
]

for column in timestamp_columns:

    df[column] = pd.to_datetime(
        df[column],
        errors="coerce",
        utc=True
    )

print("\nTimestamp data types:")
print(df[timestamp_columns].dtypes)
# -----------------------------------
# 3. Select analysis columns
# -----------------------------------

analysis_columns = [
    "id",
    "symbol",
    "name",
    "current_price",
    "market_cap",
    "market_cap_rank",
    "total_volume",
    "high_24h",
    "low_24h",
    "price_change_24h",
    "price_change_percentage_24h",
    "market_cap_change_percentage_24h",
    "circulating_supply",
    "total_supply",
    "max_supply",
    "ath",
    "ath_change_percentage",
    "atl",
    "atl_change_percentage",
    "last_updated",
    "extracted_at",
    "price_direction"
]

df = df[analysis_columns]
# -----------------------------------
# 3.1 Correct missing price direction
# -----------------------------------

df.loc[
    df["price_change_percentage_24h"].isnull(),
    "price_direction"
] = "UNKNOWN"

print("\nAnalysis dataset shape:")
print(df.shape)

print("\nAnalysis columns:")
print(df.columns.tolist())


# -----------------------------------
# 4. Save analysis dataset
# -----------------------------------

output_file = "data/processed/crypto_analysis.csv"

df.to_csv(
    output_file,
    index=False
)

print("\nAnalysis dataset saved:")
print(output_file)

# -----------------------------------
# 5. Basic analysis data quality check
# -----------------------------------

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate observations:")
print(
    df.duplicated(
        subset=["id", "last_updated"]
    ).sum()
)

print("\nAnalysis data types:")
print(df.dtypes)

# -----------------------------------
# 6. Inspect missing 24h metrics
# -----------------------------------

missing_24h = df[
    df["price_change_percentage_24h"].isnull()
]

print("\nRecords with missing 24h metrics:")
print(
    missing_24h[
        [
            "id",
            "name",
            "current_price",
            "last_updated"
        ]
    ].to_string(index=False)
)