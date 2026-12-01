import os
import json
import requests
import pandas as pd
from cleaning import clean_crypto_data
from validation import validate_crypto_data
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()

# Get API key
api_key = os.getenv("COINGECKO_API_KEY")

# CoinGecko API endpoint
url = "https://api.coingecko.com/api/v3/coins/markets"

# Parameters
params = {
    "vs_currency": "usd",
    "order": "market_cap_desc",
    "per_page": 10,
    "page": 1
}

# Headers
headers = {
    "x-cg-demo-api-key": api_key
}

# Send request
response = requests.get(
    url,
    params=params,
    headers=headers
)

print("Status code:", response.status_code)

# Stop if request failed

response.raise_for_status()

data = response.json()
#file for containing raw json dataset 
with open("data/raw/crypto_raw.json", "w") as file:
    json.dump(data, file, indent=4)

df = pd.DataFrame(data)

print("\nRaw data shape:")
print(df.shape)

print("\nRaw columns:")
print(df.columns.tolist())

clean_df = clean_crypto_data(df)
#for checking data validity
is_valid = validate_crypto_data(clean_df)
'''for adding cleaned data in file and it will append the new data under the old one 
also it checks wheter the file already exist or not '''

file_path = "data/processed/crypto_cleaned.csv"

file_exists = os.path.exists(file_path)

if file_exists:

    existing_df = pd.read_csv(file_path)

    existing_keys = set(
        zip(
            existing_df["id"],
            existing_df["last_updated"]
        )
    )

    clean_df["observation_key"] = list(
        zip(
            clean_df["id"],
            clean_df["last_updated"].astype(str)
        )
    )

    clean_df = clean_df[
        ~clean_df["observation_key"].isin(existing_keys)
    ]

    clean_df = clean_df.drop(
        columns=["observation_key"]
    )

clean_df.to_csv(
    file_path,
    mode="a",
    header=not file_exists,
    index=False
)

print("\nCleaned data:")
print(clean_df)

print("\nCleaned shape:")
print(clean_df.shape)

print("\nCleaned columns:")
print(clean_df.columns.tolist())