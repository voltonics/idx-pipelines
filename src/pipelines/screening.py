from utils.logger import log


def screen_stock(df):

    log("Starting stock screening")

    initial_rows = len(df)

    screened_df = df[

        (df["offer_volume"] > 5000)

        &

        (df["bid_volume"] > 5000)

        &

        (df["volume"] > 100000)

        &

        (df["value"] > 5000000000)

        &

        (df["close"] > df["first_trade"])

    ].copy()

    screened_df["foreign_net"] = (

        screened_df["foreign_buy"]

        -

        screened_df["foreign_sell"]

    )

    log(
        f"Screened stocks: "
        f"{len(screened_df)} "
        f"from {initial_rows}"
    )

    return screened_df