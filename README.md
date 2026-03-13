# 🤖 Binance Futures Testnet Trading Bot

A clean, production-style Python CLI application to place orders on the [Binance Futures Testnet](https://testnet.binancefuture.com) (USDT-M). Built as part of a Python Developer internship assignment.

---

## ✨ Features

- ✅ Place **Market** and **Limit** orders
- ✅ Place **Stop-Market** orders (bonus)
- ✅ Supports both **BUY** and **SELL** sides
- ✅ Full **input validation** with clear error messages
- ✅ **Structured logging** — detailed file logs + clean console output
- ✅ Proper **exception handling** for API errors, network failures, and bad input
- ✅ Clean separation of concerns: client / orders / validators / CLI layers

---

## 📁 Project Structure

```
trading_bot/
├── bot/
│   ├── __init__.py
│   ├── client.py          # Binance REST API wrapper (signing, requests, error handling)
│   ├── orders.py          # Order placement logic (market, limit, stop-market)
│   ├── validators.py      # Input validation for all CLI arguments
│   └── logging_config.py  # Structured logging to file + console
├── logs/
│   ├── market_order_sample.log
│   └── limit_order_sample.log
├── cli.py                 # CLI entry point (argparse)
├── .env.example           # Template for API credentials
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/trading-bot.git
cd trading-bot
```

### 2. Create a virtual environment

```bash
# macOS / Linux
python3 -m venv venv
source venv/bin/activate

# Windows (PowerShell)
python -m venv venv
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Get your Testnet API Keys

1. Go to **[testnet.binancefuture.com](https://testnet.binancefuture.com)**
2. Register or log in
3. Click **"API Key"** on the dashboard
4. Copy your **API Key** and **Secret Key** (secret is shown only once!)

### 5. Set up your credentials

Copy `.env.example` to a new file called `.env`:

```bash
# macOS / Linux
cp .env.example .env

# Windows (PowerShell)
copy .env.example .env
```

Edit `.env` and paste your keys:

```
BINANCE_API_KEY=your_actual_key_here
BINANCE_API_SECRET=your_actual_secret_here
```

Then load them in your terminal:

```bash
# macOS / Linux
export BINANCE_API_KEY="your_key"
export BINANCE_API_SECRET="your_secret"

# Windows (PowerShell)
$env:BINANCE_API_KEY="your_key"
$env:BINANCE_API_SECRET="your_secret"
```

---

## 🚀 Usage

```
python cli.py --symbol SYMBOL --side SIDE --type TYPE --quantity QTY [--price PRICE] [--stop-price STOP_PRICE]
```

| Argument | Required | Description |
|---|---|---|
| `--symbol` | ✅ | Trading pair e.g. `BTCUSDT` |
| `--side` | ✅ | `BUY` or `SELL` |
| `--type` | ✅ | `MARKET`, `LIMIT`, or `STOP_MARKET` |
| `--quantity` | ✅ | Amount of base asset to trade |
| `--price` | LIMIT only | Limit price |
| `--stop-price` | STOP_MARKET only | Stop trigger price |
| `--api-key` | Optional | Override env variable |
| `--api-secret` | Optional | Override env variable |

---

## 📌 Examples

### Market BUY order
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01
```

### Limit SELL order
```bash
python cli.py --symbol ETHUSDT --side SELL --type LIMIT --quantity 0.1 --price 3500
```

### Stop-Market SELL order (bonus)
```bash
python cli.py --symbol BTCUSDT --side SELL --type STOP_MARKET --quantity 0.01 --stop-price 58000
```

### Pass keys directly (alternative)
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.01 \
  --api-key YOUR_KEY --api-secret YOUR_SECRET
```

---

## 📤 Sample Output

```
==================================================
  ORDER REQUEST SUMMARY
==================================================
  Symbol     : BTCUSDT
  Side       : BUY
  Type       : MARKET
  Quantity   : 0.01
==================================================
INFO     | Placing MARKET order | symbol=BTCUSDT side=BUY quantity=0.01

==================================================
  ORDER RESPONSE
==================================================
  Order ID    : 3284719
  Symbol      : BTCUSDT
  Side        : BUY
  Type        : MARKET
  Status      : FILLED
  Orig Qty    : 0.01
  Executed Qty: 0.01
  Avg Price   : 67423.50
  Price       : 0
  Time in Force: GTC
==================================================

[SUCCESS] Order placed successfully!
```

---

## 📋 Logging

Logs are auto-saved to `logs/trading_bot_YYYYMMDD.log`.

| Handler | Level | Content |
|---|---|---|
| File | DEBUG | Full request/response details, timestamps |
| Console | INFO | Clean summary messages only |

Sample log files from testnet runs are included in the `logs/` folder.

---

## 🔒 Security Notes

- **Never commit your `.env` file** — it's listed in `.gitignore`
- Use `.env.example` as a template to share the required format safely
- Regenerate your API keys if you accidentally expose them

---

## 📝 Assumptions

- All orders target **USDT-M Futures Testnet** only
- Quantity is in the **base asset** (e.g., BTC for BTCUSDT)
- LIMIT orders default to `timeInForce=GTC` (Good Till Cancelled)
- No leverage or position management — pure order placement only
- Bot does not persist state between runs

---

## 🛠 Requirements

- Python 3.8+
- `requests` (see `requirements.txt`)
