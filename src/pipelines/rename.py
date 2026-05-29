from pathlib import Path
from datetime import datetime
import re

from utils.logger import log


def rename_files():

    folder = Path("data/raw")

    renamed_count = 0

    log("Starting file rename process")

    for file in folder.glob("*.xlsx"):

        # skip kalau sudah direname
        if file.name.startswith(
            "trd-summary-"
        ):
            continue

        match = re.search(
            r"(\d{8})",
            file.stem
        )

        if not match:

            log(
                f"Date not found in {file.name}",
                level="WARNING"
            )

            continue

        raw_date = match.group(1)

        formatted = (
            datetime.strptime(
                raw_date,
                "%Y%m%d"
            )
            .strftime("%Y-%m-%d")
        )

        new_name = (
            f"trd-summary-{formatted}.xlsx"
        )

        file.rename(
            file.with_name(
                new_name
            )
        )

        renamed_count += 1

        log(
            f"{file.name} -> {new_name}"
        )

    log(
        f"Rename process completed. "
        f"{renamed_count} file(s) renamed."
    )