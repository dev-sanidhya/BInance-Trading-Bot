import os
import sys
from dotenv import load_dotenv
from colorama import init, Fore, Style
from bot import BasicBot

# Initialize colorama for colored output
init(autoreset=True)


def print_header():
    """Print application header."""
    print("\n" + "=" * 70)
    print(Fore.CYAN + Style.BRIGHT + "    BINANCE FUTURES TRADING BOT - TESTNET MODE")
    print("=" * 70 + "\n")


def print_menu():
    """Print main menu."""
    print(Fore.YELLOW + "\n╔═══════════════════════════════════════════════════════════╗")
    print(Fore.YELLOW + "║                      MAIN MENU                            ║")
    print(Fore.YELLOW + "╚═══════════════════════════════════════════════════════════╝")
    print(Fore.GREEN + "  1. " + Fore.WHITE + "Place Market Order")
    print(Fore.GREEN + "  2. " + Fore.WHITE + "Place Limit Order")
    print(Fore.GREEN + "  3. " + Fore.WHITE + "Place Stop-Limit Order (Bonus Feature)")
    print(Fore.GREEN + "  4. " + Fore.WHITE + "View Account Balance")
    print(Fore.GREEN + "  5. " + Fore.WHITE + "View Open Orders")
    print(Fore.GREEN + "  6. " + Fore.WHITE + "Cancel Order")
    print(Fore.GREEN + "  7. " + Fore.WHITE + "Check Order Status")
    print(Fore.GREEN + "  8. " + Fore.WHITE + "Get Current Price")
    print(Fore.RED + "  0. " + Fore.WHITE + "Exit")
    print()


def get_input(prompt, input_type=str, validation=None):
    """
    Get and validate user input.
    
    Args:
        prompt: Input prompt message
        input_type: Expected type (str, float, int)
        validation: Optional validation function
        
    Returns:
        Validated input value
    """
    while True:
        try:
            user_input = input(Fore.CYAN + prompt + Fore.WHITE)
            
            if user_input.lower() == 'cancel':
                return None
                
            # Convert to appropriate type
            if input_type == float:
                value = float(user_input)
            elif input_type == int:
                value = int(user_input)
            else:
                value = user_input
                
            # Apply validation if provided
            if validation and not validation(value):
                print(Fore.RED + "✗ Invalid input. Please try again.")
                continue
                
            return value
            
        except ValueError:
            print(Fore.RED + f"✗ Invalid {input_type.__name__}. Please try again.")
        except KeyboardInterrupt:
            print("\n" + Fore.YELLOW + "Operation cancelled.")
            return None


def validate_side(side):
    """Validate order side."""
    return side.upper() in ['BUY', 'SELL']


def validate_positive(value):
    """Validate positive number."""
    return value > 0


def handle_market_order(bot):
    """Handle market order placement."""
    print(Fore.YELLOW + "\n--- Market Order ---")
    print(Fore.WHITE + "Type 'cancel' at any time to return to menu\n")
    
    symbol = get_input("Enter symbol (e.g., BTCUSDT): ", str)
    if symbol is None:
        return
    symbol = symbol.upper()
    
    side = get_input("Enter side (BUY/SELL): ", str, validate_side)
    if side is None:
        return
    side = side.upper()
    
    # Show current price
    current_price = bot.get_symbol_price(symbol)
    if current_price:
        print(Fore.CYAN + f"Current {symbol} price: {current_price}")
    
    quantity = get_input("Enter quantity: ", float, validate_positive)
    if quantity is None:
        return
    
    # Confirm order
    print(Fore.YELLOW + f"\nConfirm Market {side} Order:")
    print(Fore.WHITE + f"  Symbol: {symbol}")
    print(Fore.WHITE + f"  Side: {side}")
    print(Fore.WHITE + f"  Quantity: {quantity}")
    
    confirm = get_input("\nProceed? (yes/no): ", str)
    if confirm and confirm.lower() == 'yes':
        result = bot.place_market_order(symbol, side, quantity)
        if result:
            print(Fore.GREEN + "\n✓ Market order executed successfully!")
        else:
            print(Fore.RED + "\n✗ Failed to execute market order.")
    else:
        print(Fore.YELLOW + "Order cancelled.")


def handle_limit_order(bot):
    """Handle limit order placement."""
    print(Fore.YELLOW + "\n--- Limit Order ---")
    print(Fore.WHITE + "Type 'cancel' at any time to return to menu\n")
    
    symbol = get_input("Enter symbol (e.g., BTCUSDT): ", str)
    if symbol is None:
        return
    symbol = symbol.upper()
    
    side = get_input("Enter side (BUY/SELL): ", str, validate_side)
    if side is None:
        return
    side = side.upper()
    
    # Show current price
    current_price = bot.get_symbol_price(symbol)
    if current_price:
        print(Fore.CYAN + f"Current {symbol} price: {current_price}")
    
    quantity = get_input("Enter quantity: ", float, validate_positive)
    if quantity is None:
        return
    
    price = get_input("Enter limit price: ", float, validate_positive)
    if price is None:
        return
    
    # Confirm order
    print(Fore.YELLOW + f"\nConfirm Limit {side} Order:")
    print(Fore.WHITE + f"  Symbol: {symbol}")
    print(Fore.WHITE + f"  Side: {side}")
    print(Fore.WHITE + f"  Quantity: {quantity}")
    print(Fore.WHITE + f"  Price: {price}")
    
    confirm = get_input("\nProceed? (yes/no): ", str)
    if confirm and confirm.lower() == 'yes':
        result = bot.place_limit_order(symbol, side, quantity, price)
        if result:
            print(Fore.GREEN + "\n✓ Limit order placed successfully!")
        else:
            print(Fore.RED + "\n✗ Failed to place limit order.")
    else:
        print(Fore.YELLOW + "Order cancelled.")


def handle_stop_limit_order(bot):
    """Handle stop-limit order placement."""
    print(Fore.YELLOW + "\n--- Stop-Limit Order (Bonus Feature) ---")
    print(Fore.WHITE + "Type 'cancel' at any time to return to menu\n")
    
    symbol = get_input("Enter symbol (e.g., BTCUSDT): ", str)
    if symbol is None:
        return
    symbol = symbol.upper()
    
    side = get_input("Enter side (BUY/SELL): ", str, validate_side)
    if side is None:
        return
    side = side.upper()
    
    # Show current price
    current_price = bot.get_symbol_price(symbol)
    if current_price:
        print(Fore.CYAN + f"Current {symbol} price: {current_price}")
    
    quantity = get_input("Enter quantity: ", float, validate_positive)
    if quantity is None:
        return
    
    stop_price = get_input("Enter stop price: ", float, validate_positive)
    if stop_price is None:
        return
    
    limit_price = get_input("Enter limit price: ", float, validate_positive)
    if limit_price is None:
        return
    
    # Confirm order
    print(Fore.YELLOW + f"\nConfirm Stop-Limit {side} Order:")
    print(Fore.WHITE + f"  Symbol: {symbol}")
    print(Fore.WHITE + f"  Side: {side}")
    print(Fore.WHITE + f"  Quantity: {quantity}")
    print(Fore.WHITE + f"  Stop Price: {stop_price}")
    print(Fore.WHITE + f"  Limit Price: {limit_price}")
    
    confirm = get_input("\nProceed? (yes/no): ", str)
    if confirm and confirm.lower() == 'yes':
        result = bot.place_stop_limit_order(symbol, side, quantity, stop_price, limit_price)
        if result:
            print(Fore.GREEN + "\n✓ Stop-Limit order placed successfully!")
        else:
            print(Fore.RED + "\n✗ Failed to place stop-limit order.")
    else:
        print(Fore.YELLOW + "Order cancelled.")


def handle_view_balance(bot):
    """Handle balance viewing."""
    print(Fore.YELLOW + "\n--- Account Balance ---\n")
    
    balance = bot.get_account_balance()
    if balance:
        print(Fore.CYAN + "Asset Balances:")
        print(Fore.WHITE + "-" * 60)
        for asset in balance:
            if float(asset['balance']) > 0:
                print(f"  {asset['asset']:10} | "
                      f"Balance: {float(asset['balance']):>15.8f} | "
                      f"Available: {float(asset['availableBalance']):>15.8f}")
        print("-" * 60)
    else:
        print(Fore.RED + "✗ Failed to retrieve balance.")


def handle_view_open_orders(bot):
    """Handle viewing open orders."""
    print(Fore.YELLOW + "\n--- Open Orders ---\n")
    
    symbol = get_input("Enter symbol (or press Enter for all): ", str)
    if symbol == "":
        symbol = None
    elif symbol:
        symbol = symbol.upper()
    
    orders = bot.get_open_orders(symbol)
    if orders is not None:
        if len(orders) == 0:
            print(Fore.CYAN + "No open orders found.")
        else:
            print(Fore.CYAN + f"Found {len(orders)} open order(s):\n")
            for order in orders:
                print(Fore.WHITE + "-" * 60)
                print(f"  Order ID: {order['orderId']}")
                print(f"  Symbol: {order['symbol']}")
                print(f"  Type: {order['type']}")
                print(f"  Side: {order['side']}")
                print(f"  Price: {order['price']}")
                print(f"  Quantity: {order['origQty']}")
                print(f"  Status: {order['status']}")
                if 'stopPrice' in order and order['stopPrice'] != '0':
                    print(f"  Stop Price: {order['stopPrice']}")
            print("-" * 60)
    else:
        print(Fore.RED + "✗ Failed to retrieve open orders.")


def handle_cancel_order(bot):
    """Handle order cancellation."""
    print(Fore.YELLOW + "\n--- Cancel Order ---\n")
    
    symbol = get_input("Enter symbol (e.g., BTCUSDT): ", str)
    if symbol is None:
        return
    symbol = symbol.upper()
    
    order_id = get_input("Enter order ID: ", int, validate_positive)
    if order_id is None:
        return
    
    confirm = get_input(f"\nConfirm cancel order {order_id} for {symbol}? (yes/no): ", str)
    if confirm and confirm.lower() == 'yes':
        result = bot.cancel_order(symbol, order_id)
        if result:
            print(Fore.GREEN + f"\n✓ Order {order_id} cancelled successfully!")
        else:
            print(Fore.RED + "\n✗ Failed to cancel order.")
    else:
        print(Fore.YELLOW + "Cancellation aborted.")


def handle_order_status(bot):
    """Handle checking order status."""
    print(Fore.YELLOW + "\n--- Order Status ---\n")
    
    symbol = get_input("Enter symbol (e.g., BTCUSDT): ", str)
    if symbol is None:
        return
    symbol = symbol.upper()
    
    order_id = get_input("Enter order ID: ", int, validate_positive)
    if order_id is None:
        return
    
    order = bot.get_order_status(symbol, order_id)
    if order:
        print(Fore.CYAN + "\nOrder Details:")
        print(Fore.WHITE + "-" * 60)
        print(f"  Order ID: {order['orderId']}")
        print(f"  Symbol: {order['symbol']}")
        print(f"  Type: {order['type']}")
        print(f"  Side: {order['side']}")
        print(f"  Price: {order['price']}")
        print(f"  Original Qty: {order['origQty']}")
        print(f"  Executed Qty: {order['executedQty']}")
        print(f"  Status: {order['status']}")
        if 'stopPrice' in order and order['stopPrice'] != '0':
            print(f"  Stop Price: {order['stopPrice']}")
        print("-" * 60)
    else:
        print(Fore.RED + "✗ Failed to retrieve order status.")


def handle_get_price(bot):
    """Handle getting current price."""
    print(Fore.YELLOW + "\n--- Current Price ---\n")
    
    symbol = get_input("Enter symbol (e.g., BTCUSDT): ", str)
    if symbol is None:
        return
    symbol = symbol.upper()
    
    price = bot.get_symbol_price(symbol)
    if price:
        print(Fore.GREEN + f"\n{symbol} Current Price: {price}")
    else:
        print(Fore.RED + "\n✗ Failed to retrieve price.")


def main():
    """Main application entry point."""
    # Load environment variables
    load_dotenv()
    
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')
    
    # Validate credentials
    if not api_key or not api_secret:
        print(Fore.RED + "Error: API credentials not found!")
        print(Fore.YELLOW + "Please create a .env file with your Binance Testnet credentials.")
        print(Fore.YELLOW + "See .env.example for reference.")
        sys.exit(1)
    
    if api_key == 'your_api_key_here' or api_secret == 'your_api_secret_here':
        print(Fore.RED + "Error: Please update your API credentials in the .env file!")
        print(Fore.YELLOW + "Replace 'your_api_key_here' and 'your_api_secret_here' with actual values.")
        sys.exit(1)
    
    # Initialize bot
    try:
        bot = BasicBot(api_key, api_secret, testnet=True)
        print_header()
        print(Fore.GREEN + "✓ Bot initialized successfully!\n")
        print(Fore.CYAN + f"Logs are being saved to: logs/trading_bot_{bot.logger.handlers[0].baseFilename.split('_')[-1]}")
        
        # Test connection by getting balance
        print(Fore.YELLOW + "\nTesting connection...")
        balance = bot.get_usdt_balance()
        if balance is not None:
            print(Fore.GREEN + f"✓ Connection successful! USDT Balance: {balance}")
        else:
            print(Fore.RED + "✗ Connection test failed. Please check your API credentials.")
            print(Fore.YELLOW + "\n⚠️  Troubleshooting Steps:")
            print(Fore.WHITE + "1. Verify your API keys are from Binance FUTURES Testnet:")
            print(Fore.CYAN + "   https://testnet.binancefuture.com")
            print(Fore.WHITE + "2. Ensure API key has 'Enable Futures' permission")
            print(Fore.WHITE + "3. Check that you copied the keys correctly (no extra spaces)")
            print(Fore.WHITE + "4. Try regenerating new API keys if the issue persists")
            print(Fore.WHITE + "5. Make sure you're logged into the testnet and keys are active\n")
            
            retry = get_input("Would you like to continue anyway to update credentials? (yes/no): ", str)
            if not retry or retry.lower() != 'yes':
                sys.exit(1)
            
    except Exception as e:
        print(Fore.RED + f"Error initializing bot: {e}")
        sys.exit(1)
    
    # Main menu loop
    while True:
        try:
            print_menu()
            choice = get_input("Enter your choice (0-8): ", str)
            
            if choice is None or choice == '0':
                print(Fore.CYAN + "\nThank you for using the Binance Futures Trading Bot!")
                print(Fore.YELLOW + "Remember: This is TESTNET mode - no real funds involved.")
                break
            
            if choice == '1':
                handle_market_order(bot)
            elif choice == '2':
                handle_limit_order(bot)
            elif choice == '3':
                handle_stop_limit_order(bot)
            elif choice == '4':
                handle_view_balance(bot)
            elif choice == '5':
                handle_view_open_orders(bot)
            elif choice == '6':
                handle_cancel_order(bot)
            elif choice == '7':
                handle_order_status(bot)
            elif choice == '8':
                handle_get_price(bot)
            else:
                print(Fore.RED + "✗ Invalid choice. Please try again.")
                
        except KeyboardInterrupt:
            print("\n\n" + Fore.YELLOW + "Interrupted by user. Exiting...")
            break
        except Exception as e:
            print(Fore.RED + f"\n✗ An error occurred: {e}")
            print(Fore.YELLOW + "Please check the logs for details.")


if __name__ == "__main__":
    main()
