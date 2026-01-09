# Setup Guide for Binance Futures Trading Bot

## Step 1: Create Binance Testnet Account

1. Visit https://testnet.binancefuture.com
2. Click on "Register" or use your GitHub account to sign up
3. Complete the registration process
4. You'll receive 10,000 USDT in testnet funds automatically

## Step 2: Generate API Credentials

1. Log into your testnet account at https://testnet.binancefuture.com
2. Navigate to API Management (usually in account settings or profile)
3. Click "Create API Key"
4. Save your **API Key** and **Secret Key** securely
   - ⚠️ Keep these private - never share them publicly
   - The secret key is only shown once

## Step 3: Setup the Project

### Install Python
Make sure you have Python 3.8 or higher installed:
```bash
python --version
```

### Clone/Download the Project
Download the project files to your computer.

### Install Dependencies
Open a terminal in the project directory and run:
```bash
pip install -r requirements.txt
```

This will install:
- `python-binance` - Official Binance Python library
- `requests` - For HTTP requests
- `colorama` - For colored terminal output
- `python-dotenv` - For environment variables

### Configure API Credentials
1. Copy the `.env.example` file to `.env`:
   ```bash
   cp .env.example .env
   ```
   On Windows Command Prompt:
   ```cmd
   copy .env.example .env
   ```

2. Edit the `.env` file with your API credentials:
   ```
   BINANCE_API_KEY=your_actual_api_key_here
   BINANCE_API_SECRET=your_actual_secret_key_here
   ```

## Step 4: Run the Bot

Start the trading bot:
```bash
python main.py
```

You should see the main menu with options to place orders, view balance, etc.

## Step 5: Test the Bot

### Test 1: Check Balance
- Select option 4 to view your account balance
- You should see your 10,000 USDT testnet balance

### Test 2: Check Current Price
- Select option 8
- Enter a symbol like `BTCUSDT`
- View the current market price

### Test 3: Place a Market Order
- Select option 1
- Symbol: `BTCUSDT`
- Side: `BUY`
- Quantity: `0.001` (small amount for testing)
- Confirm the order

### Test 4: Place a Limit Order
- Select option 2
- Symbol: `BTCUSDT`
- Side: `SELL`
- Quantity: `0.001`
- Price: Set higher than current market price
- Confirm the order

### Test 5: View Open Orders
- Select option 5
- See your pending limit order

### Test 6: Cancel Order
- Select option 6
- Enter symbol and order ID from previous step
- Confirm cancellation

### Test 7: Stop-Limit Order (Bonus)
- Select option 3
- Test the bonus feature with stop and limit prices

## Understanding Order Types

### Market Order
- Executes immediately at the best available price
- Use when you want instant execution
- Example: Buy 0.001 BTC right now

### Limit Order
- Executes only at specified price or better
- Use when you want to control the price
- Example: Buy 0.001 BTC but only if price drops to $45,000

### Stop-Limit Order (Bonus Feature)
- Two-stage order: Stop price triggers the limit order
- Use for automated risk management
- Example: 
  - Current price: $50,000
  - Stop price: $49,000 (trigger point)
  - Limit price: $48,500 (execution price)
  - If price drops to $49,000, a limit sell order at $48,500 is placed

## Common Symbols to Trade

- `BTCUSDT` - Bitcoin / USDT
- `ETHUSDT` - Ethereum / USDT
- `BNBUSDT` - Binance Coin / USDT
- `ADAUSDT` - Cardano / USDT
- `SOLUSDT` - Solana / USDT

## Troubleshooting

### Error: "API credentials not found"
- Make sure you created the `.env` file
- Check that credentials are properly set (no quotes needed)

### Error: "Connection test failed"
- Verify your API key and secret are correct
- Ensure you're using TESTNET credentials, not production
- Check your internet connection

### Error: "Insufficient balance"
- Check your testnet balance (option 4)
- Request more testnet funds from Binance testnet faucet

### Error: "Invalid symbol"
- Make sure symbol format is correct (e.g., `BTCUSDT`, not `BTC-USDT`)
- Check that the symbol exists on Binance Futures

## Log Files

All operations are logged to the `logs/` directory:
- File format: `trading_bot_YYYYMMDD.log`
- Contains API calls, responses, and errors
- Include these logs when reporting issues

## Tips for Success

1. **Start Small**: Use small quantities (0.001) for testing
2. **Check Logs**: Review logs after each operation
3. **Understand Order Types**: Read the order type descriptions
4. **Monitor Orders**: Use option 5 to track your open orders
5. **Test Thoroughly**: Try all features before submitting

## What to Submit

For the job application, submit:
1. Your GitHub repository with the code
2. Screenshots of successful order executions
3. Log files showing various operations
4. Brief documentation of any enhancements you made

## Important Reminders

⚠️ **TESTNET ONLY**: This bot uses testnet - no real money involved

✓ **Safe to Experiment**: Feel free to test all features

📝 **Keep Logs**: Save your log files for submission

🔒 **Security**: Never share your API keys (even testnet ones)

## Need Help?

- Check the main [README.md](README.md) file
- Review the code comments in `bot.py` and `main.py`
- Check Binance Futures Testnet documentation
- Review your log files for error details

---

Good luck with your application! 🚀
