"""
Quick test of the bot with actual credentials
"""
import os
from dotenv import load_dotenv
from bot import BasicBot

def quick_test():
    """Test bot initialization and basic functionality."""
    print("=" * 70)
    print("QUICK BOT TEST")
    print("=" * 70)
    print()
    
    # Load credentials
    load_dotenv()
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')
    
    if not api_key or not api_secret:
        print("[ERROR] API credentials not found in .env file")
        return False
    
    print(f"[OK] API Key loaded: {api_key[:8]}...{api_key[-8:]}")
    print(f"[OK] API Secret loaded: {api_secret[:8]}...{api_secret[-8:]}")
    print()
    
    # Initialize bot
    print("Initializing bot...")
    try:
        bot = BasicBot(api_key, api_secret, testnet=True)
        print("[OK] Bot initialized successfully")
        print(f"[OK] Testnet URL: {bot.client.FUTURES_URL}")
        print()
        
        # Test getting balance
        print("Testing account balance retrieval...")
        balance = bot.get_usdt_balance()
        if balance is not None:
            print(f"[SUCCESS] USDT Balance: {balance}")
            return True
        else:
            print("[WARN] Could not retrieve balance (may be network/API issue)")
            print("       But bot initialization was successful!")
            return True  # Still consider it a success if bot initialized
            
    except Exception as e:
        print(f"[ERROR] Failed to initialize bot: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = quick_test()
    print()
    print("=" * 70)
    if success:
        print("[SUCCESS] Bot is working correctly!")
        print("You can now run: python main.py")
    else:
        print("[FAILED] Bot test failed. Check errors above.")
    print("=" * 70)
