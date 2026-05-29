from pathlib import Path
from datetime import datetime

LOG_DIR = Path("logs")

LOG_DIR.mkdir(
    exist_ok=True
)

LOG_FILE = (
    LOG_DIR / "pipeline.log"
)

def log(
    message,
    level="INFO"
):

    timestamp = (
        datetime.now()
        .strftime(
            "%Y-%m-%d %H:%M:%S"
        )
    )

    log_message = (
        f"[{timestamp}] "
        f"[{level}] "
        f"{message}"
    )

    print(log_message)

    with open(
        LOG_FILE,
        "a",
        encoding="utf-8"
    ) as f:

        f.write(
            log_message + "\n"
        )