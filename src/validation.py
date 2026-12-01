import pandas as pd


def validate_crypto_data(df):

    errors = []

    # -----------------------------------
    # 1. Check required columns
    # -----------------------------------

    required_columns = [
        "id",
        "symbol",
        "name",
        "current_price",
        "market_cap",
        "market_cap_rank",
        "total_volume",
        "last_updated",
        "extracted_at"
    ]

    for column in required_columns:

        if column not in df.columns:
            errors.append(
                f"Missing required column: {column}"
            )

    # -----------------------------------
    # 2. Check missing critical values
    # -----------------------------------

    critical_columns = [
        "id",
        "symbol",
        "name",
        "current_price",
        "market_cap",
        "last_updated",
        "extracted_at"
    ]

    for column in critical_columns:

        if column in df.columns:

            missing_count = df[column].isnull().sum()

            if missing_count > 0:
                errors.append(
                    f"{column} contains {missing_count} missing values"
                )

    # -----------------------------------
    # 3. Check current price
    # -----------------------------------

    if "current_price" in df.columns:

        invalid_prices = (
            df["current_price"] <= 0
        ).sum()

        if invalid_prices > 0:
            errors.append(
                f"{invalid_prices} records have invalid current prices"
            )

    # -----------------------------------
    # 4. Check market cap
    # -----------------------------------

    if "market_cap" in df.columns:

        invalid_market_cap = (
            df["market_cap"] < 0
        ).sum()

        if invalid_market_cap > 0:
            errors.append(
                f"{invalid_market_cap} records have negative market cap"
            )

    # -----------------------------------
    # 5. Check trading volume
    # -----------------------------------

    if "total_volume" in df.columns:

        invalid_volume = (
            df["total_volume"] < 0
        ).sum()

        if invalid_volume > 0:
            errors.append(
                f"{invalid_volume} records have negative trading volume"
            )

    # -----------------------------------
    # 6. Check duplicate observations
    # -----------------------------------

    if "id" in df.columns and "last_updated" in df.columns:

        duplicates = df.duplicated(
            subset=["id", "last_updated"]
        ).sum()

        if duplicates > 0:
            errors.append(
                f"{duplicates} duplicate observations found"
            )

    # -----------------------------------
    # 7. Check timestamps
    # -----------------------------------

    timestamp_columns = [
        "last_updated",
        "extracted_at"
    ]

    for column in timestamp_columns:

        if column in df.columns:

            invalid_timestamps = (
                df[column].isnull()
            ).sum()

            if invalid_timestamps > 0:
                errors.append(
                    f"{column} contains invalid timestamps"
                )

    # -----------------------------------
    # 8. Final validation result
    # -----------------------------------

    if len(errors) == 0:

        print("\nData validation PASSED")

        return True

    else:

        print("\nData validation FAILED")

        print("\nValidation errors:")

        for error in errors:
            print("-", error)

        return False
    
