"""
API Connection Test Script
This script helps diagnose Binance Futures Testnet API connection issues.
"""

import os
from dotenv import load_dotenv
from binance.client import Client
from binance.exceptions import BinanceAPIException

def test_connection():
    """Test Binance Futures Testnet connection with detailed diagnostics."""
    
    # Load credentials
    load_dotenv()
    api_key = os.getenv('BINANCE_API_KEY')
    api_secret = os.getenv('BINANCE_API_SECRET')
    
    print("=" * 70)
    print("BINANCE FUTURES TESTNET CONNECTION TEST")
    print("=" * 70)
    print()
    
    # Check credentials
    print("Step 1: Checking credentials...")
    if not api_key or not api_secret:
        print("[ERROR] API credentials not found in .env file")
        return False
    
    print(f"[OK] API Key found: {api_key[:8]}...{api_key[-8:]}")
    print(f"[OK] API Secret found: {api_secret[:8]}...{api_secret[-8:]}")
    print()
    
    # Initialize client
    print("Step 2: Initializing Binance client...")
    try:
        # Use direct REST API calls instead of python-binance client for testing
        import requests
        base_url = 'https://testnet.binancefuture.com/fapi'
        print(f"[OK] Using testnet URL: {base_url}")
        print()
    except Exception as e:
        print(f"[ERROR] Failed to initialize: {e}")
        return False
    
    # Test 1: Futures server time (unauthenticated)
    print("Step 3: Testing Futures server connection...")
    try:
        import requests
        response = requests.get(f'{base_url}/v1/time', timeout=10)
        if response.status_code == 200:
            server_time = response.json()
            print(f"[OK] Futures server time: {server_time}")
            print()
        else:
            print(f"[WARN] Server returned status {response.status_code}")
            print()
    except Exception as e:
        print(f"[WARN] Could not get server time: {e}")
        print("   Continuing with other tests...")
        print()
    
    # Test 2: Futures ping (unauthenticated)
    print("Step 4: Testing Futures API ping...")
    try:
        import requests
        response = requests.get(f'{base_url}/v1/ping', timeout=10)
        if response.status_code == 200:
            print(f"[OK] Futures ping successful")
            print()
        else:
            print(f"[ERROR] Ping failed with status {response.status_code}")
            print()
    except Exception as e:
        print(f"[ERROR] {e}")
        print()
    
    # Test 3: Account balance (authenticated)
    print("Step 5: Testing authenticated request (Account Balance)...")
    try:
        import requests
        import time
        import hmac
        import hashlib
        from urllib.parse import urlencode
        
        # Create signed request
        timestamp = int(time.time() * 1000)
        params = {
            'timestamp': timestamp,
            'recvWindow': 10000  # Add larger receive window
        }
        query_string = urlencode(params)
        signature = hmac.new(
            api_secret.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        params['signature'] = signature
        
        headers = {'X-MBX-APIKEY': api_key}
        response = requests.get(
            f'{base_url}/v2/balance',
            params=params,
            headers=headers,
            timeout=10
        )
        
        if response.status_code == 200:
            balance = response.json()
            print(f"[OK] Authentication successful!")
            print(f"[OK] Account balance retrieved:")
            for asset in balance:
                if float(asset['balance']) > 0:
                    print(f"   {asset['asset']}: {asset['balance']}")
            print()
            return True
        else:
            print(f"❌ Request failed with status {response.status_code}")
            print(f"   Response: {response.text}")
            print()
            
            try:
                error_data = response.json()
                if 'code' in error_data:
                    code = error_data['code']
                    msg = error_data.get('msg', '')
                    
                    if code == -1109:
                        print("[DIAGNOSIS] Invalid account (Error -1109)")
                        print()
                        print("This usually means:")
                        print("   1. Your account needs to be ACTIVATED on the Futures testnet")
                        print("   2. Log into https://testnet.binancefuture.com with your browser")
                        print("   3. Make sure you can see the trading interface")
                        print("   4. Try placing a test order manually on the website first")
                        print("   5. This initializes your account for API access")
                        print()
                        print("   Alternative: Your API keys might be from the SPOT testnet")
                        print("   (testnet.binance.vision) instead of FUTURES testnet")
                        print("   (testnet.binancefuture.com)")
                        print()
                    elif code == -2015:
                        print("[DIAGNOSIS] Invalid API-key, IP, or permissions")
                        print()
                        print("SOLUTIONS:")
                        print("   1. Verify you're using FUTURES Testnet API keys from:")
                        print("      https://testnet.binancefuture.com")
                        print()
                        print("   2. Check API Key Permissions:")
                        print("      - Log into https://testnet.binancefuture.com")
                        print("      - Go to API Management")
                        print("      - Ensure 'Enable Futures' is checked")
                        print("      - IP restrictions should be EMPTY for testnet")
                        print()
                        print("   3. Generate NEW API keys:")
                        print("      - Delete the old API key")
                        print("      - Create a new one")
                        print("      - Make sure to enable 'Futures' permission")
                        print("      - Copy the new keys to your .env file")
                        print()
                    elif code == -1021:
                        print("[DIAGNOSIS] Timestamp synchronization issue")
                        print("SOLUTION: Check your system clock is synchronized")
                        print()
                    else:
                        print(f"[DIAGNOSIS] Error code {code}: {msg}")
                        print()
            except:
                pass
            
            return False
    except Exception as e:
        print(f"[ERROR] {e}")
        import traceback
        traceback.print_exc()
        print()
        return False
    
    print("=" * 70)


if __name__ == "__main__":
    print()
    success = test_connection()
    print("=" * 70)
    
    if success:
        print("[SUCCESS] CONNECTION TEST PASSED")
        print("Your API credentials are working correctly!")
        print("You can now run: python main.py")
    else:
        print("[FAILED] CONNECTION TEST FAILED")
        print("Please follow the troubleshooting steps above.")
    
    print("=" * 70)
    print()
