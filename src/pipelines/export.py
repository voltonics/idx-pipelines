from pathlib import Path
import pandas as pd

from utils.logger import log


def export_data(
    cleaned_df,
    screened_df,
    errors
):

    log("Starting export process")

    Path(
        "data/cleaned"
    ).mkdir(
        parents=True,
        exist_ok=True
    )

    Path(
        "data/errors"
    ).mkdir(
        parents=True,
        exist_ok=True
    )

    cleaned_path = (
        "data/cleaned/clean_stock.csv"
    )

    screened_path = (
        "data/cleaned/screened_stock.csv"
    )

    error_path = (
        "data/errors/error_records.csv"
    )

    cleaned_df.to_csv(
        cleaned_path,
        index=False
    )

    log(
        f"Cleaned data exported: "
        f"{cleaned_path}"
    )

    screened_df.to_csv(
        screened_path,
        index=False
    )

    log(
        f"Screened data exported: "
        f"{screened_path}"
    )

    error_df = pd.DataFrame(
        errors
    )

    error_df.to_csv(
        error_path,
        index=False
    )

    log(
        f"Validation errors exported: "
        f"{error_path}"
    )

    log(
        "Export process completed"
    )
    log(
    f"Cleaned rows: "
    f"{len(cleaned_df)}"
)

    log(
        f"Screened rows: "
        f"{len(screened_df)}"
    )

    log(
        f"Validation errors: "
        f"{len(errors)}"
    )