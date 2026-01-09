"""
Test script for the Trading Bot
Tests basic functionality without requiring API credentials
"""

import sys
import os

def test_imports():
    """Test that all required modules can be imported."""
    print("=" * 70)
    print("TEST 1: Testing Module Imports")
    print("=" * 70)
    
    try:
        import bot
        print("[PASS] bot module imported successfully")
    except ImportError as e:
        print(f"[FAIL] Failed to import bot: {e}")
        return False
    
    try:
        import main
        print("[PASS] main module imported successfully")
    except ImportError as e:
        print(f"[FAIL] Failed to import main: {e}")
        return False
    
    try:
        from binance.client import Client
        from binance.exceptions import BinanceAPIException, BinanceRequestException
        print("[PASS] binance library imported successfully")
    except ImportError as e:
        print(f"[FAIL] Failed to import binance library: {e}")
        print("       Run: pip install python-binance")
        return False
    
    try:
        from dotenv import load_dotenv
        print("[PASS] python-dotenv imported successfully")
    except ImportError as e:
        print(f"[FAIL] Failed to import dotenv: {e}")
        print("       Run: pip install python-dotenv")
        return False
    
    try:
        from colorama import init, Fore, Style
        print("[PASS] colorama imported successfully")
    except ImportError as e:
        print(f"[FAIL] Failed to import colorama: {e}")
        print("       Run: pip install colorama")
        return False
    
    return True


def test_bot_class_structure():
    """Test that BasicBot class has all required methods."""
    print("\n" + "=" * 70)
    print("TEST 2: Testing BasicBot Class Structure")
    print("=" * 70)
    
    try:
        from bot import BasicBot
        
        # Check if class exists
        if not hasattr(BasicBot, '__init__'):
            print("[FAIL] BasicBot class missing __init__ method")
            return False
        print("[PASS] BasicBot class has __init__ method")
        
        # Check required methods
        required_methods = [
            'place_market_order',
            'place_limit_order',
            'place_stop_limit_order',
            'get_account_balance',
            'get_usdt_balance',
            'get_symbol_price',
            'get_open_orders',
            'cancel_order',
            'get_order_status'
        ]
        
        missing_methods = []
        for method in required_methods:
            if not hasattr(BasicBot, method):
                missing_methods.append(method)
        
        if missing_methods:
            print(f"[FAIL] Missing methods: {', '.join(missing_methods)}")
            return False
        
        print(f"[PASS] All required methods present ({len(required_methods)} methods)")
        return True
        
    except Exception as e:
        print(f"[FAIL] Error testing BasicBot class: {e}")
        return False


def test_bot_initialization():
    """Test bot initialization with dummy credentials."""
    print("\n" + "=" * 70)
    print("TEST 3: Testing Bot Initialization (with dummy credentials)")
    print("=" * 70)
    
    try:
        from bot import BasicBot
        
        # Use dummy credentials for initialization test
        # This will fail at API level but should initialize the class
        dummy_key = "test_api_key_12345"
        dummy_secret = "test_api_secret_67890"
        
        print("Attempting to initialize bot with test credentials...")
        bot = BasicBot(dummy_key, dummy_secret, testnet=True)
        
        # Check if logger was set up
        if hasattr(bot, 'logger'):
            print("[PASS] Logger initialized")
        else:
            print("[FAIL] Logger not initialized")
            return False
        
        # Check if client was created
        if hasattr(bot, 'client'):
            print("[PASS] Client object created")
        else:
            print("[FAIL] Client object not created")
            return False
        
        # Check testnet URL configuration
        if hasattr(bot.client, 'FUTURES_URL'):
            futures_url = bot.client.FUTURES_URL
            if 'testnet.binancefuture.com' in futures_url:
                print(f"[PASS] Testnet URL configured correctly: {futures_url}")
            else:
                print(f"[WARN] Testnet URL may not be correct: {futures_url}")
        else:
            print("[WARN] FUTURES_URL attribute not found (may be set dynamically)")
        
        return True
        
    except Exception as e:
        print(f"[FAIL] Error initializing bot: {e}")
        import traceback
        traceback.print_exc()
        return False


def test_logging_setup():
    """Test that logging directory and files are created."""
    print("\n" + "=" * 70)
    print("TEST 4: Testing Logging Setup")
    print("=" * 70)
    
    try:
        from bot import BasicBot
        
        dummy_key = "test_key"
        dummy_secret = "test_secret"
        bot = BasicBot(dummy_key, dummy_secret, testnet=True)
        
        # Check if logs directory exists
        if os.path.exists('logs'):
            print("[PASS] Logs directory exists")
        else:
            print("[FAIL] Logs directory not created")
            return False
        
        # Check if log file was created
        from datetime import datetime
        log_filename = f'logs/trading_bot_{datetime.now().strftime("%Y%m%d")}.log'
        if os.path.exists(log_filename):
            print(f"[PASS] Log file created: {log_filename}")
        else:
            print(f"[WARN] Log file not found: {log_filename}")
            print("       (This may be normal if no logging has occurred yet)")
        
        return True
        
    except Exception as e:
        print(f"[FAIL] Error testing logging: {e}")
        return False


def test_cli_functions():
    """Test that CLI functions exist."""
    print("\n" + "=" * 70)
    print("TEST 5: Testing CLI Functions")
    print("=" * 70)
    
    try:
        import main
        
        # Check for main CLI handler functions
        required_functions = [
            'handle_market_order',
            'handle_limit_order',
            'handle_stop_limit_order',
            'handle_view_balance',
            'handle_view_open_orders',
            'handle_cancel_order',
            'handle_order_status',
            'handle_get_price',
            'get_input',
            'validate_side',
            'validate_positive'
        ]
        
        missing_functions = []
        for func in required_functions:
            if not hasattr(main, func):
                missing_functions.append(func)
        
        if missing_functions:
            print(f"[FAIL] Missing functions: {', '.join(missing_functions)}")
            return False
        
        print(f"[PASS] All CLI functions present ({len(required_functions)} functions)")
        return True
        
    except Exception as e:
        print(f"[FAIL] Error testing CLI functions: {e}")
        return False


def main():
    """Run all tests."""
    print("\n")
    print("=" * 70)
    print("TRADING BOT TEST SUITE")
    print("=" * 70)
    print("\nNote: These tests check code structure and imports.")
    print("      API functionality requires valid testnet credentials.\n")
    
    tests = [
        ("Module Imports", test_imports),
        ("Bot Class Structure", test_bot_class_structure),
        ("Bot Initialization", test_bot_initialization),
        ("Logging Setup", test_logging_setup),
        ("CLI Functions", test_cli_functions),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            print(f"\n[ERROR] Test '{test_name}' crashed: {e}")
            results.append((test_name, False))
    
    # Summary
    print("\n" + "=" * 70)
    print("TEST SUMMARY")
    print("=" * 70)
    
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        status = "PASS" if result else "FAIL"
        print(f"{test_name:30} [{status}]")
    
    print("-" * 70)
    print(f"Total: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n[SUCCESS] All tests passed! The bot structure is correct.")
        print("          Next step: Configure .env file with your API credentials")
        print("          and run: python main.py")
        return 0
    else:
        print(f"\n[WARNING] {total - passed} test(s) failed. Please review the errors above.")
        return 1


if __name__ == "__main__":
    sys.exit(main())
