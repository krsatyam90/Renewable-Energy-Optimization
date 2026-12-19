# Renewable Energy Optimization

**Applied ML** · [Portfolio](https://github.com/krsatyam90/product-portfolio)

How should forecast uncertainty affect a storage decision?

```mermaid
flowchart LR
  A["Solar and wind data"] --> B["Forecast"] --> C["Storage plan"]
  style A fill:#fff2cb,stroke:#87532c,color:#241d18
  style B fill:#ffcfba,stroke:#a23f20,color:#241d18
  style C fill:#28221e,stroke:#28221e,color:#ffffff
```

## Weather check

Run `python serve.py` and open http://127.0.0.1:8014. Select a city to fetch modelled wind speed and solar radiation from [Open-Meteo](https://open-meteo.com/). The weather panel uses no API key. It stays separate from the historical production model because the locations and features differ.

## Where to start

```bash
git clone https://github.com/krsatyam90/Renewable-Energy-Optimization.git energy
cd energy
```

Open the [analysis notebook](Renewable_energy_optimization.ipynb) or review the [Python export](renewable_energy_optimization%20%281%29.py) and [hourly production data](renewable%20energy%20production%20%282%29.csv).

The script estimates production from energy source, month, day of year and year. It explores decision trees, random forests and XGBoost. The current random split measures performance on a mix of dates. It cannot establish how well the model forecasts a future month.

## Local setup

In a fresh virtual environment, install the imported libraries.

```bash
python -m pip install -r requirements.txt
python "renewable_energy_optimization (1).py"
```

The script reads the bundled CSV and writes a local model in the working directory. It includes interactive plots and a local Flask service. Review notebook paths separately if using Colab.

After training, send a JSON POST to `http://127.0.0.1:5000/predict` with `{"Source":2,"monthName":1,"dayOfYear":32,"Year":2023}`. Source 1 means solar and 2 means wind. Months start at zero. The endpoint serves the decision tree. Dates and inputs are checked before prediction.

## A better forecast test

Reserve the last complete month and train on earlier dates. Compare each prediction with production from the same source and hour one day earlier. Keep rows with missing history separate. Report mean absolute error by source and count large overestimates during high-demand hours if demand data becomes available.

Before using the estimate for storage planning, I would model the cost of a shortfall. A low average error can conceal the hours when the operator has to purchase backup power. Storage savings remain an open question.

## License

MIT
