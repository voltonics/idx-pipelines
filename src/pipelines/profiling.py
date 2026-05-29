import pandas as pd

from utils.logger import log


def profile_data(df):

    log("Starting data profiling")

    row_count = len(df)

    column_count = len(df.columns)

    duplicate_count = (
        df.duplicated().sum()
    )

    null_count = (
        df.isnull().sum()
    )

    report = pd.DataFrame({
        "column": df.columns,
        "dtype": df.dtypes.astype(str),
        "missing_values": null_count.values
    })

    report.to_csv(
        "reports/profiling_report.csv",
        index=False
    )

    log(
        f"Rows: {row_count}"
    )

    log(
        f"Columns: {column_count}"
    )

    log(
        f"Duplicates: {duplicate_count}"
    )
    log(
    f"Unique Stocks: {df['Kode Saham'].nunique()}"
)
    log(
        "Profiling report exported"
    )

    return report