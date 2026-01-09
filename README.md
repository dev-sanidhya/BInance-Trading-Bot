# Binance Futures Trading Bot

A simplified trading bot for Binance Futures Testnet (USDT-M) with support for market, limit, and stop-limit orders.

## Features

- **Order Types**: Market, Limit, Stop-Limit (bonus feature)
- **Order Sides**: Buy and Sell
- **Logging**: Complete logging of API requests, responses, and errors
- **Error Handling**: Robust error handling and validation
- **CLI Interface**: User-friendly command-line interface
- **Testnet Support**: Designed for Binance Futures Testnet

## Prerequisites

1. Register for Binance Futures Testnet account at: https://testnet.binancefuture.com
2. Generate API Key and Secret Key from the testnet dashboard
3. Python 3.8 or higher

## Installation

1. Clone this repository or download the files

2. Install required packages:
```bash
pip install -r requirements.txt
```

3. Create a `.env` file from the example:
```bash
cp .env.example .env
```

4. Edit `.env` and add your Binance Testnet API credentials:
```
BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_api_secret_here
```

## Usage

### Run the bot:
```bash
python main.py
```

### Available Commands:

1. **Market Order**: 
   - Executes immediately at current market price
   - Example: Buy 0.001 BTC at market price

2. **Limit Order**: 
   - Executes only at specified price or better
   - Example: Sell 0.001 BTC at $50,000

3. **Stop-Limit Order** (Bonus Feature):
   - Places a limit order when stop price is reached
   - Example: Stop at $49,000, Limit at $48,500

4. **View Balance**: Check your USDT balance

5. **View Open Orders**: See all pending orders

6. **Cancel Order**: Cancel a specific order by ID

## Project Structure

```
TradingBot/
├── bot.py              # Main trading bot class
├── main.py             # CLI interface
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variables template
├── README.md           # This file
└── logs/              # Log files directory
```

## Logging

All operations are logged to `logs/trading_bot.log` including:
- API requests and responses
- Order placements and executions
- Errors and exceptions

## Safety Notes

⚠️ **This bot is designed for TESTNET ONLY**
- Uses testnet.binancefuture.com
- No real money involved
- For learning and testing purposes

## Order Type Examples

### Market Order
- **Buy**: Purchase immediately at best available price
- **Sell**: Sell immediately at best available price

### Limit Order
- **Buy Limit**: Buy only at specified price or lower
- **Sell Limit**: Sell only at specified price or higher

### Stop-Limit Order (Bonus)
- **Buy Stop-Limit**: When price rises to stop price, place buy limit order
- **Sell Stop-Limit**: When price falls to stop price, place sell limit order

## Error Handling

The bot handles various error scenarios:
- Invalid API credentials
- Insufficient balance
- Invalid symbols or quantities
- Network errors
- API rate limits

## Author

Developed for Junior Python Developer position - Crypto Trading Bot

## License

This project is for educational and application purposes.
