### Screening Configuration

The screening rules used in this project are fully customizable and can be modified according to different trading strategies or research objectives.

The current implementation uses the fourth week of May 2026 trading data as an example and applies the following filters:

* Volume > 100,000
* Trading Value > 5,000,000,000
* Close Price > First Trade Price
* Bid Volume > 5,000
* Offer Volume > 5,000

Additional metrics such as Foreign Net can also be incorporated into the screening process.

The screening logic is implemented inside:

```text
src/pipelines/screening.py
```

and can be adjusted to support different momentum, liquidity, accumulation, or custom trading strategies.
