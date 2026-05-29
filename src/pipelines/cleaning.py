import pandas as pd

from utils.logger import log


def clean_data(df):

    log("Starting data cleaning")

    original_rows = len(df)

    rename_map = {

        "Kode Saham": "stock_code",
        "Sebelumnya": "previous",
        "Open Price": "open_price",
        "Tanggal Perdagangan Terakhir": "trade_date",
        "First Trade": "first_trade",
        "Tertinggi": "high",
        "Terendah": "low",
        "Penutupan": "close",
        "Volume": "volume",
        "Nilai": "value",
        "Frekuensi": "frequency",
        "Offer Volume": "offer_volume",
        "Bid Volume": "bid_volume",
        "Foreign Buy": "foreign_buy",
        "Foreign Sell": "foreign_sell"

    }

    log("Renaming columns")

    df = df.rename(
        columns=rename_map
    )

    selected_columns = [

        "stock_code",
        "previous",
        "open_price",
        "trade_date",
        "first_trade",
        "high",
        "low",
        "close",
        "volume",
        "value",
        "frequency",
        "offer_volume",
        "bid_volume",
        "foreign_buy",
        "foreign_sell"

    ]

    log("Selecting required columns")

    df = df[selected_columns]

    numeric_columns = [

        "previous",
        "open_price",
        "first_trade",
        "high",
        "low",
        "close",
        "volume",
        "value",
        "frequency",
        "offer_volume",
        "bid_volume",
        "foreign_buy",
        "foreign_sell"

    ]

    log("Converting numeric columns")

    for col in numeric_columns:

        df[col] = pd.to_numeric(
            df[col],
            errors="coerce"
        )

    log("Formatting trade_date")

    df["trade_date"] = pd.to_datetime(
        df["trade_date"],
        errors="coerce"
    )

    duplicate_count = (
        df.duplicated().sum()
    )

    log(
        f"Duplicates found: {duplicate_count}"
    )

    df = df.drop_duplicates()

    df = df.reset_index(
        drop=True
    )

    cleaned_rows = len(df)

    log(
        f"Cleaning completed. "
        f"{original_rows} -> {cleaned_rows} rows"
    )

    return df