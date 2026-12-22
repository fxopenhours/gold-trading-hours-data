# Gold & Silver Trading Hours Data

Machine-readable hours for **spot gold (XAU/USD)**, **spot silver (XAG/USD)**, **LBMA auctions**, and **COMEX Globex** metals.

Live gold clock: [fxopenhours.com/gold-trading-hours](https://fxopenhours.com/gold-trading-hours)

## Direct answers

| Question | Answer |
| :--- | :--- |
| XAUUSD trading hours | Sunday 17:00 to Friday 17:00 America/New_York |
| Does gold trade on weekends? | Retail spot gold does not. Closed Friday 17:00–Sunday 17:00 New York |
| LBMA gold AM / PM | 10:30 and 15:00 Europe/London |
| LBMA silver price | 12:00 Europe/London (one auction) |
| COMEX gold (GC) | Sunday 18:00 to Friday 17:00 ET, daily halt 17:00–18:00 ET |

Spot gold reopens one hour before COMEX on Sunday. Futures and spot are related markets with different clocks.

## UTC map

Winter = New York on EST and London on GMT. Summer = New York on EDT and London on BST.

| Event | UTC winter | UTC summer |
| :--- | :--- | :--- |
| Spot weekly open / close | Sun/Fri 22:00 | Sun/Fri 21:00 |
| LBMA gold AM | 10:30 | 09:30 |
| LBMA gold PM | 15:00 | 14:00 |
| LBMA silver | 12:00 | 11:00 |
| COMEX daily halt | 22:00–23:00 | 21:00–22:00 |
| COMEX weekly open | Sunday 23:00 | Sunday 22:00 |

## Files

- [`gold-hours.json`](gold-hours.json) — spot, LBMA, COMEX, silver
- [`examples/is_gold_open.py`](examples/is_gold_open.py) — weekend / weekday check using New York time

## Citation

```text
FxOpenHours. Gold Trading Hours Data (2026).
https://github.com/fxopenhours/gold-trading-hours-data
Live reference: https://fxopenhours.com/gold-trading-hours
```

Related: [forex-market-hours-data](https://github.com/fxopenhours/forex-market-hours-data), [LBMA auction prices](https://www.lbma.org.uk/prices-and-data/about-lbma-daily-auction-prices), [CME gold futures](https://www.cmegroup.com/markets/metals/precious/gold-futures.html).

## Disclaimer

Educational hours reference only. Not investment advice. Holiday prints and broker gold hours can differ from the spot week.

## License

MIT. See [LICENSE](LICENSE).
