
import requests
import pandas as pd
from pathlib import Path

# Project configuration
BASE_URL = "https://api.worldbank.org/v2/country/all/indicator"

START_YEAR = 2015
END_YEAR = 2024

INDICATORS = {
    "NY.GDP.MKTP.CD": "GDP_USD",
    "SP.POP.TOTL": "Population",
    "FP.CPI.TOTL.ZG": "Inflation_Percent",
    "SL.UEM.TOTL.ZS": "Unemployment_Percent",
}

# Find the project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"
RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)


def fetch_indicator(indicator_code, indicator_name):
    """Fetch one indicator from the World Bank API."""

    url = f"{BASE_URL}/{indicator_code}"

    params = {
        "date": f"{START_YEAR}:{END_YEAR}",
        "format": "json",
        "per_page": 20000,
    }

    print(f"Fetching {indicator_name}...")

    response = requests.get(url, params=params, timeout=60)
    response.raise_for_status()

    result = response.json()

    if len(result) < 2 or result[1] is None:
        print(f"No data returned for {indicator_name}")
        return pd.DataFrame()

    records = []

    for item in result[1]:
        records.append({
            "country_code": item["country"]["id"],
            "country": item["country"]["value"],
            "year": int(item["date"]),
            "indicator_code": indicator_code,
            "indicator": indicator_name,
            "value": item["value"],
        })

    return pd.DataFrame(records)


def main():
    all_data = []

    for code, name in INDICATORS.items():
        try:
            df = fetch_indicator(code, name)

            if not df.empty:
                all_data.append(df)

        except requests.RequestException as error:
            print(f"API error for {name}: {error}")

    if not all_data:
        print("No data collected. Please check your internet connection.")
        return

    final_df = pd.concat(all_data, ignore_index=True)

    output_file = RAW_DATA_DIR / "world_bank_global_indicators.csv"
    final_df.to_csv(output_file, index=False)

    print("\nData collection completed!")
    print(f"Total records: {len(final_df):,}")
    print(f"Countries: {final_df['country_code'].nunique()}")
    print(f"Years: {final_df['year'].min()} - {final_df['year'].max()}")
    print(f"Saved to: {output_file}")


if __name__ == "__main__":
    main()
