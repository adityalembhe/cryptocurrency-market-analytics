import pandas as pd
from datetime import datetime, timezone


def clean_crypto_data(df):

    # -----------------------------------
    # 1. Create a copy of the raw data
    # -----------------------------------

    clean_df = df.copy()

    # -----------------------------------
    # 2. Select useful analytical columns
    # -----------------------------------

    columns_to_keep = [
        "id",
        "symbol",
        "name",
        "current_price",
        "market_cap",
        "market_cap_rank",
        "fully_diluted_valuation",
        "total_volume",
        "high_24h",
        "low_24h",
        "price_change_24h",
        "price_change_percentage_24h",
        "market_cap_change_24h",
        "market_cap_change_percentage_24h",
        "circulating_supply",
        "total_supply",
        "max_supply",
        "ath",
        "ath_change_percentage",
        "ath_date",
        "atl",
        "atl_change_percentage",
        "atl_date",
        "last_updated"
    ]

    clean_df = clean_df[columns_to_keep]

    # -----------------------------------
    # 3. Clean text columns
    # -----------------------------------

    clean_df["id"] = (
        clean_df["id"]
        .astype(str)
        .str.strip()
        .str.lower()
    )

    clean_df["symbol"] = (
        clean_df["symbol"]
        .astype(str)
        .str.strip()
        .str.upper()
    )

    clean_df["name"] = (
        clean_df["name"]
        .astype(str)
        .str.strip()
    )

    # -----------------------------------
    # 4. Convert numerical columns
    # -----------------------------------

    numeric_columns = [
        "current_price",
        "market_cap",
        "market_cap_rank",
        "fully_diluted_valuation",
        "total_volume",
        "high_24h",
        "low_24h",
        "price_change_24h",
        "price_change_percentage_24h",
        "market_cap_change_24h",
        "market_cap_change_percentage_24h",
        "circulating_supply",
        "total_supply",
        "max_supply",
        "ath",
        "ath_change_percentage",
        "atl",
        "atl_change_percentage"
    ]

    for column in numeric_columns:
        clean_df[column] = pd.to_numeric(
            clean_df[column],
            errors="coerce"
        )

    # -----------------------------------
    # 5. Convert date/time columns
    # -----------------------------------

    clean_df["ath_date"] = pd.to_datetime(
        clean_df["ath_date"],
        errors="coerce",
        utc=True
    )

    clean_df["atl_date"] = pd.to_datetime(
        clean_df["atl_date"],
        errors="coerce",
        utc=True
    )

    clean_df["last_updated"] = pd.to_datetime(
        clean_df["last_updated"],
        errors="coerce",
        utc=True
    )

    # -----------------------------------
    # 6. Remove duplicate observations
    # -----------------------------------

    clean_df = clean_df.drop_duplicates(
        subset=["id", "last_updated"]
    )

    # -----------------------------------
    # 7. Validate current price
    # -----------------------------------

    clean_df = clean_df[
        clean_df["current_price"] > 0
    ]

    # -----------------------------------
    # 8. Create price direction
    # -----------------------------------

    def get_price_direction(x):

        if pd.isna(x):
            return "UNKNOWN"

        elif x > 0:
            return "UP"

        elif x < 0:
            return "DOWN"

        else:
            return "UNCHANGED"

    clean_df["price_direction"] = (
        clean_df["price_change_percentage_24h"]
        .apply(get_price_direction)
    )

    # -----------------------------------
    # 9. Add extraction timestamp
    # -----------------------------------

    clean_df["extracted_at"] = datetime.now(timezone.utc)

    # -----------------------------------
    # 10. Reset DataFrame index
    # -----------------------------------

    clean_df = clean_df.reset_index(drop=True)

    return clean_df