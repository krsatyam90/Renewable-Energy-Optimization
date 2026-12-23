# How useful is yesterday’s power output?

Before using a forecast to plan backup power, I wanted a simple comparison. If I use the reading from the same hour yesterday, does that give me a smaller average error than using last week’s reading?

## Reproduce the comparison

Run `python evaluate.py` with Python 3.11 or newer. It uses the standard library and [the hourly readings](production.csv).

For each hour in the last 28 days ending 30 June 2023, I compared two estimates against actual production. Both use readings that were already available at that hour. The table shows mean absolute error in the units of the Production column. Lower is better.

| Source | Hours compared | 24 hours earlier | 168 hours earlier |
| --- | ---: | ---: | ---: |
| Solar | 672 | 336.10 | 462.59 |
| Wind | 672 | 1,225.21 | 1,882.04 |

Yesterday’s reading had the smaller average error for both sources in this window. I’d check more seasons and measure the cost of underestimating demand for backup power before using this for scheduling.

I matched readings in UTC by source and time. Across the full file I skipped two blank values and excluded two source-hour combinations with more than one reading. Each row in the comparison needs both prior readings. This is a rolling comparison, so later estimates can use earlier observations from the same 28 days.

## Other experiments

- Run `python serve.py` and open [Weather context](http://127.0.0.1:8014) for current Open-Meteo conditions. This needs internet access. The historical comparison runs offline.
- [The notebook](analysis.ipynb) and [Python script](explore.py) explore calendar features, decision trees, random forests and XGBoost. Install `python -m pip install -r requirements.txt` first. The script starts a local Flask experiment after the plots close. Its random split cannot establish how well it predicts future dates.
- The [original CSV](renewable%20energy%20production.csv) uses a different date format. I kept it for comparison. The saved model in the archive is unused.

## License

MIT
