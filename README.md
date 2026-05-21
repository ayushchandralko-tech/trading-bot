# Binance Futures Testnet Trading Bot

A Python trading bot for placing orders on Binance Futures Testnet (USDT-M) with CLI and Web UI interfaces.

## Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Configure API Credentials
Edit `.env` file with your Binance Futures Testnet credentials:
```
BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_api_secret_here
```

Get credentials at: https://testnet.binancefuture.com/

### 3. Run the Bot

**Option A: CLI Interface**
```bash
# MARKET BUY order
python -m trading_bot.bot.cli BTCUSDT BUY MARKET 0.001

# LIMIT SELL order
python -m trading_bot.bot.cli BTCUSDT SELL LIMIT 0.001 --price 50000

# Test connection
python -m trading_bot.bot.cli BTCUSDT BUY MARKET 0.001 --test-connection
```

**Option B: Web UI**
```bash
python app.py
```
Then open http://localhost:5000 in your browser.

## Features

- Place MARKET and LIMIT orders
- Support BUY and SELL sides
- Input validation
- Structured logging to `logs/` directory
- Exception handling for API errors and network failures
- Modern web interface with real-time feedback

## CLI Arguments

- `symbol`: Trading symbol (e.g., BTCUSDT, ETHUSDT)
- `side`: Order side (BUY or SELL)
- `order_type`: Order type (MARKET or LIMIT)
- `quantity`: Order quantity
- `--price`: Order price (required for LIMIT orders)

## Web UI Features

- Connection test to Binance Futures Testnet
- Account information display
- Order placement form with validation
- Real-time order response display
- Responsive design

## Project Structure

```
trading_bot/
├── trading_bot/bot/       # Core modules (client, orders, validators, logging, CLI)
├── templates/             # Web UI templates
├── app.py                 # Flask web application
├── requirements.txt       # Dependencies
└── .env                   # API credentials (not in git)
```

## Dependencies

- `python-binance==1.0.19` - Binance API wrapper
- `python-dotenv==1.0.0` - Environment variable management
- `flask==3.0.0` - Web framework for UI

## Assumptions

- Uses Binance Futures Testnet (USDT-M) exclusively
- LIMIT orders use GTC (Good Till Cancelled) time in force
- User provides valid quantity/price precision for trading pairs
- API credentials stored in `.env` file

## Documentation

Binance Futures Testnet API: https://binance-docs.github.io/apidocs/futures/en/
