import pandas as pd
from pathlib import Path

from utils.logger import log

def extract_files():

    raw_folder = Path(
        "data/raw"
    )

    dfs = []

    files = sorted(
        raw_folder.glob("*.xlsx")
    )

    if not files:

        raise FileNotFoundError(
            "No Excel files found"
        )

    for file in files:

        log(
            f"Reading {file.name}"
        )

        df = pd.read_excel(file)

        df["source_file"] = (
            file.name
        )

        dfs.append(df)

    master_df = pd.concat(
        dfs,
        ignore_index=True
    )

    log(
        f"Rows: {master_df.shape[0]}"
    )

    log(
        f"Columns: {master_df.shape[1]}"
    )

    return master_df