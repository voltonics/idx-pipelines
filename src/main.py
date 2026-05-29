from pipelines.rename import rename_files
from pipelines.extract import extract_files
from pipelines.profiling import profile_data
from pipelines.cleaning import clean_data
from pipelines.validation import validate_data
from pipelines.screening import screen_stock
from pipelines.export import export_data

from utils.logger import log


def main():

    log("===== PIPELINE STARTED =====")

    # 1. Rename files
    rename_files()

    # 2. Extract data
    raw_df = extract_files()

    # 3. Profiling
    profile_data(raw_df)

    # 4. Cleaning
    cleaned_df = clean_data(raw_df)

    # 5. Validation
    errors = validate_data(cleaned_df)

    # 6. Screening
    screened_df = screen_stock(cleaned_df)

    # 7. Export
    export_data(
        cleaned_df,
        screened_df,
        errors
    )

    log("===== PIPELINE FINISHED =====")


if __name__ == "__main__":
    main()