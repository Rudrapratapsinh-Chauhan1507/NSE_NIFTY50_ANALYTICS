# 📈 Nifty 50 Price Prediction

An end-to-end machine learning project that automatically collects **NSE Bhavcopy data**, engineers technical indicators, and predicts next-day Nifty 50 closing prices using **XGBoost**.

> ⚠️ **Disclaimer:** This project is built purely for **educational and learning purposes**. It is not financial advice. Do not use this for real trading decisions.

---

## 🗂️ Project Structure

```
nse_bhavcopy_project/
│
├── app/
│   ├── api/
│   │   ├── session.py          # NSE session warm-up & headers
│   │   └── downloader.py       # Bhavcopy ZIP downloader with retry logic
│   │
│   ├── processing/
│   │   ├── extractor.py        # ZIP extraction → raw CSV
│   │   ├── parser.py           # Filter Nifty 50 row from bhavcopy
│   │   └── transformer.py      # Type casting & column standardisation
│   │
│   ├── utils/
│   │   └── dates.py            # Weekday date range generator
│   │
│   ├── config.py               # All constants & configuration
│   ├── logger.py               # Logger setup
│   └── pipeline.py             # Main orchestration pipeline
│
├── data/
│   ├── extracted_pd_csvs/      # Raw bhavcopy CSVs (one per trading day)
│   └── output/
│       └── nifty50_1year_dataset.csv   # Final clean dataset
│
├── price_pred/
│   └── Nifty501.ipynb          # Exploratory ML notebook
│
├── price_pred_final/
│   └── Nifty50.ipynb           # Final ML notebook (regression + classification)
│
├── log/
│   └── bhavcopy.log            # Pipeline run logs
│
├── main.py                     # Entry point
└── README.md
```

---

## ⚙️ How It Works

### Phase 1 — Data Pipeline

The pipeline automatically downloads NSE Bhavcopy ZIP files, extracts them, and builds a clean 1-year OHLCV dataset for Nifty 50.

```
Session Warm-up → Download ZIP → Extract CSV → Parse Nifty 50 Row → Type Cast → Merge & Save
```

**Key features:**
- **Incremental mode** — only downloads dates that are missing from the existing dataset
- **Retry logic** — exponential backoff with up to 3 attempts per date
- **Rate limiting** — 1.5s sleep between requests to respect NSE servers
- **Auto deduplication** — merges new rows with existing data, removes duplicates

**Result:** 246 clean rows | April 2025 – April 2026 | ~9 minutes runtime

---

### Phase 2 — ML Prediction

The Jupyter notebook engineers 15 features and trains two XGBoost models validated with TimeSeriesSplit.

**Features engineered:**

| Category | Features |
|---|---|
| Technical Indicators | RSI (14), MACD, MACD Signal, Bollinger Upper, Bollinger Lower |
| Lag Features | lag_1, lag_2, lag_3, lag_4, lag_5 (last 5 closing prices) |
| Return Momentum | RETURN_1 (1-day %), RETURN_5 (5-day %) |
| Volume | NET_TRDQTY |
| Calendar | month, day_of_week |

**Models trained:**

| Model | Type | Target | Validation |
|---|---|---|---|
| XGBRegressor | Regression | Next day Close Price | MAE |
| XGBClassifier | Multi-class | UP / SIDEWAYS / DOWN | Accuracy |

- Classification threshold: **±0.2%** (smaller moves = SIDEWAYS)
- Validation: **TimeSeriesSplit with 5 folds** (no look-ahead leakage)
- Signal output: prediction fires only when **confidence > 60%**, else HOLD

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Rudrapratapsinh-Chauhan1507/NSE_NIFTY50_ANALYTICS.git
cd nse_bhavcopy_project
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run the data pipeline

```bash
python main.py
```

This will:
- Warm up the NSE session
- Download missing bhavcopy ZIPs for the past 1 year
- Parse and build `data/output/nifty50_1year_dataset.csv`

### 4. Run the ML notebook

```bash
cd price_pred_final
jupyter notebook Nifty50.ipynb
```

---

## 📦 Dependencies

```txt
pandas
numpy
requests
tqdm
xgboost
scikit-learn
joblib
jupyter
```

Install all at once:

```bash
pip install pandas numpy requests tqdm xgboost scikit-learn joblib jupyter
```

---

## 📊 Dataset Columns

| Column | Description |
|---|---|
| `DATE` | Trading date |
| `OPEN_PRICE` | Opening price |
| `HIGH_PRICE` | Day high |
| `LOW_PRICE` | Day low |
| `CLOSE_PRICE` | Closing price |
| `PREV_CL_PR` | Previous closing price |
| `NET_TRDQTY` | Net traded quantity (volume) |
| `NET_TRDVAL` | Net traded value |
| `TRADES` | Number of trades |
| `HI_52_WK` | 52-week high |
| `LO_52_WK` | 52-week low |

---

## 📉 Sample Charts

### Nifty 50 with Bollinger Bands
![alt text](BB.png)
Price rallied from ~24,000 to ~26,400 (May–Nov 2025) before a sharp selloff to ~22,000 (Feb–Apr 2026).

### RSI Indicator
![alt text](RSI.png)
Overbought (>70) in Sep–Nov 2025 during the rally. Oversold (<30) in Jan–Mar 2026 during the correction.

### MACD
![alt text](MACD.png)
Deeply negative MACD from Feb 2026 onward — one of the strongest bearish signals in the dataset.

### Market Volatility (10-Day Rolling)
![alt text](MV.png)
Volatility was extremely low (0.003–0.006) from Sep 2025 through Jan 2026, then exploded to 0.02 during the Mar–Apr 2026 selloff.

---

## 💡 Key Learnings

1. **NSE requires session warm-up** — the API rejects cold requests; visiting the homepage first sets valid cookies
2. **Incremental pipelines save time** — checking existing data before downloading prevents redundant API calls
3. **TimeSeriesSplit is non-negotiable** — standard k-fold leaks future data into training on time series
4. **Feature engineering > hyperparameter tuning** — RSI, MACD, and lag features had more impact than model tuning
5. **Confidence thresholding** — a model that says "I don't know" (HOLD) when uncertain is more honest than always picking a side
6. **246 rows is not enough for production** — market regimes change; this is a learning exercise, not a trading system

---

## 🛠️ Tech Stack

![Python](https://img.shields.io/badge/Python-3.12-blue?style=flat-square&logo=python)
![XGBoost](https://img.shields.io/badge/XGBoost-latest-orange?style=flat-square)
![Pandas](https://img.shields.io/badge/Pandas-latest-150458?style=flat-square&logo=pandas)
![scikit-learn](https://img.shields.io/badge/scikit--learn-latest-F7931E?style=flat-square&logo=scikitlearn)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=flat-square&logo=jupyter)

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

---

*Built for learning. Not financial advice.*
