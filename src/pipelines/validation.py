import pandas as pd

from utils.logger import log


def validate_data(df):

    log("Starting validation")

    errors = []

    for idx, row in df.iterrows():

        # ====================
        # HIGH < LOW
        # ====================

        if row["high"] < row["low"]:

            errors.append({
                "row": idx,
                "stock_code": row["stock_code"],
                "error": "HIGH_LESS_THAN_LOW"
            })

        # ====================
        # CLOSE > HIGH
        # ====================

        if row["close"] > row["high"]:

            errors.append({
                "row": idx,
                "stock_code": row["stock_code"],
                "error": "CLOSE_ABOVE_HIGH"
            })

        # ====================
        # CLOSE < LOW
        # ====================

        if row["close"] < row["low"]:

            errors.append({
                "row": idx,
                "stock_code": row["stock_code"],
                "error": "CLOSE_BELOW_LOW"
            })

        # ====================
        # NEGATIVE VOLUME
        # ====================

        if row["volume"] < 0:

            errors.append({
                "row": idx,
                "stock_code": row["stock_code"],
                "error": "NEGATIVE_VOLUME"
            })

        # ====================
        # NEGATIVE VALUE
        # ====================

        if row["value"] < 0:

            errors.append({
                "row": idx,
                "stock_code": row["stock_code"],
                "error": "NEGATIVE_VALUE"
            })

        # ====================
        # EMPTY STOCK CODE
        # ====================

        if pd.isna(row["stock_code"]):

            errors.append({
                "row": idx,
                "stock_code": None,
                "error": "MISSING_STOCK_CODE"
            })

    log(
        f"Validation completed. "
        f"{len(errors)} errors found."
    )

    return errors
