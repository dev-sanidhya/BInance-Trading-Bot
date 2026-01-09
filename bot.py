import logging
import os
from datetime import datetime
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceRequestException
from typing import Dict, Optional, List


class BasicBot:
    """
    A simplified trading bot for Binance Futures Testnet.
    Supports market, limit, and stop-limit orders with comprehensive logging.
    """
    
    def __init__(self, api_key: str, api_secret: str, testnet: bool = True):
        """
        Initialize the trading bot.
        
        Args:
            api_key: Binance API key
            api_secret: Binance API secret
            testnet: Whether to use testnet (default: True)
        """
        self.api_key = api_key
        self.api_secret = api_secret
        self.testnet = testnet
        
        # Setup logging first
        self._setup_logging()
        
        # Initialize client with proper testnet configuration
        if testnet:
            # For Binance Futures Testnet - configure properly
            # The python-binance library needs explicit testnet configuration
            try:
                # Create client with testnet flag and proper configuration
                self.client = Client(api_key, api_secret, testnet=True)
                
                # Explicitly set Futures testnet URLs (required for Futures testnet)
                # Base URL: https://testnet.binancefuture.com
                self.client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'
                self.client.FUTURES_DATA_URL = 'https://testnet.binancefuture.com/fapi'
                self.client.FUTURES_TESTNET_URL = 'https://testnet.binancefuture.com/fapi'
                
                self.logger.info("Configured for Binance Futures Testnet")
                self.logger.info(f"Futures API URL: {self.client.FUTURES_URL}")
            except Exception as e:
                self.logger.warning(f"Initial testnet config attempt failed: {e}")
                # Fallback: manual initialization with URL override
                self.client = Client(api_key, api_secret)
                self.client.FUTURES_URL = 'https://testnet.binancefuture.com/fapi'
                self.client.FUTURES_DATA_URL = 'https://testnet.binancefuture.com/fapi'
                self.logger.info("Using fallback testnet configuration")
        else:
            self.client = Client(api_key, api_secret)
        
        self.logger.info("=" * 70)
        self.logger.info("Trading Bot Initialized")
        self.logger.info(f"Testnet Mode: {testnet}")
        if hasattr(self.client, 'FUTURES_URL'):
            self.logger.info(f"Futures API URL: {self.client.FUTURES_URL}")
        self.logger.info("=" * 70)
        
    def _setup_logging(self):
        """Configure logging for the bot."""
        # Create logs directory if it doesn't exist
        if not os.path.exists('logs'):
            os.makedirs('logs')
            
        # Configure logger
        self.logger = logging.getLogger('TradingBot')
        self.logger.setLevel(logging.DEBUG)
        
        # File handler
        log_filename = f'logs/trading_bot_{datetime.now().strftime("%Y%m%d")}.log'
        file_handler = logging.FileHandler(log_filename)
        file_handler.setLevel(logging.DEBUG)
        
        # Console handler with UTF-8 encoding support
        import sys
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.INFO)
        # Set encoding to handle special characters safely
        if hasattr(sys.stdout, 'reconfigure'):
            try:
                sys.stdout.reconfigure(encoding='utf-8', errors='replace')
            except:
                pass
        
        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            datefmt='%Y-%m-%d %H:%M:%S'
        )
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        # Add handlers
        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)
        
    def _log_api_call(self, method: str, params: Dict):
        """Log API call details."""
        self.logger.info(f"API Call: {method}")
        self.logger.debug(f"Parameters: {params}")
        
    def _log_api_response(self, response: Dict):
        """Log API response details."""
        self.logger.info(f"API Response: {response}")
        
    def _log_error(self, error: Exception):
        """Log error details."""
        self.logger.error(f"Error: {type(error).__name__} - {str(error)}")
        
    def get_account_balance(self) -> Optional[Dict]:
        """
        Get account balance information.
        
        Returns:
            Dictionary with balance information or None on error
        """
        try:
            self._log_api_call("futures_account_balance", {})
            balance = self.client.futures_account_balance()
            self._log_api_response(balance)
            return balance
        except BinanceAPIException as e:
            self._log_error(e)
            return None
        except Exception as e:
            self._log_error(e)
            return None
            
    def get_usdt_balance(self) -> Optional[float]:
        """
        Get USDT balance.
        
        Returns:
            USDT balance as float or None on error
        """
        try:
            balance = self.get_account_balance()
            if balance:
                for asset in balance:
                    if asset['asset'] == 'USDT':
                        available = float(asset['availableBalance'])
                        self.logger.info(f"Available USDT Balance: {available}")
                        return available
            return None
        except Exception as e:
            self._log_error(e)
            return None
            
    def get_symbol_price(self, symbol: str) -> Optional[float]:
        """
        Get current price for a symbol.
        
        Args:
            symbol: Trading pair (e.g., 'BTCUSDT')
            
        Returns:
            Current price as float or None on error
        """
        try:
            self._log_api_call("futures_symbol_ticker", {"symbol": symbol})
            ticker = self.client.futures_symbol_ticker(symbol=symbol)
            price = float(ticker['price'])
            self.logger.info(f"{symbol} Current Price: {price}")
            return price
        except BinanceAPIException as e:
            self._log_error(e)
            return None
        except Exception as e:
            self._log_error(e)
            return None
            
    def place_market_order(self, symbol: str, side: str, quantity: float) -> Optional[Dict]:
        """
        Place a market order.
        
        Args:
            symbol: Trading pair (e.g., 'BTCUSDT')
            side: 'BUY' or 'SELL'
            quantity: Amount to trade
            
        Returns:
            Order response or None on error
        """
        try:
            params = {
                "symbol": symbol,
                "side": side,
                "type": "MARKET",
                "quantity": quantity
            }
            
            self._log_api_call("futures_create_order", params)
            self.logger.info(f"Placing MARKET {side} order for {quantity} {symbol}")
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='MARKET',
                quantity=quantity
            )
            
            self._log_api_response(order)
            self.logger.info(f"[SUCCESS] Order Placed Successfully!")
            self.logger.info(f"  Order ID: {order['orderId']}")
            self.logger.info(f"  Status: {order['status']}")
            self.logger.info(f"  Executed Qty: {order['executedQty']}")
            
            return order
            
        except BinanceAPIException as e:
            self._log_error(e)
            error_msg = str(e)
            # Provide helpful message for common errors
            if '-2019' in error_msg or 'Margin is insufficient' in error_msg:
                self.logger.error(f"[ERROR] Insufficient margin/balance for this order")
                self.logger.error(f"[ERROR] Error details: {e}")
            else:
                self.logger.error(f"[ERROR] Binance API Error: {e}")
            return None
        except Exception as e:
            self._log_error(e)
            self.logger.error(f"[ERROR] Error: {e}")
            return None
            
    def place_limit_order(self, symbol: str, side: str, quantity: float, price: float) -> Optional[Dict]:
        """
        Place a limit order.
        
        Args:
            symbol: Trading pair (e.g., 'BTCUSDT')
            side: 'BUY' or 'SELL'
            quantity: Amount to trade
            price: Limit price
            
        Returns:
            Order response or None on error
        """
        try:
            params = {
                "symbol": symbol,
                "side": side,
                "type": "LIMIT",
                "quantity": quantity,
                "price": price,
                "timeInForce": "GTC"
            }
            
            self._log_api_call("futures_create_order", params)
            self.logger.info(f"Placing LIMIT {side} order for {quantity} {symbol} at {price}")
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='LIMIT',
                quantity=quantity,
                price=price,
                timeInForce='GTC'  # Good Till Cancel
            )
            
            self._log_api_response(order)
            self.logger.info(f"[SUCCESS] Limit Order Placed Successfully!")
            self.logger.info(f"  Order ID: {order['orderId']}")
            self.logger.info(f"  Status: {order['status']}")
            self.logger.info(f"  Price: {order['price']}")
            
            return order
            
        except BinanceAPIException as e:
            self._log_error(e)
            self.logger.error(f"[ERROR] Binance API Error: {e}")
            return None
        except Exception as e:
            self._log_error(e)
            self.logger.error(f"[ERROR] Error: {e}")
            return None
            
    def place_stop_limit_order(self, symbol: str, side: str, quantity: float, 
                               stop_price: float, limit_price: float) -> Optional[Dict]:
        """
        Place a stop-limit order (Bonus Feature).
        
        Args:
            symbol: Trading pair (e.g., 'BTCUSDT')
            side: 'BUY' or 'SELL'
            quantity: Amount to trade
            stop_price: Stop trigger price
            limit_price: Limit price after stop is triggered
            
        Returns:
            Order response or None on error
        """
        try:
            params = {
                "symbol": symbol,
                "side": side,
                "type": "STOP",
                "quantity": quantity,
                "stopPrice": stop_price,
                "price": limit_price,
                "timeInForce": "GTC"
            }
            
            self._log_api_call("futures_create_order", params)
            self.logger.info(f"Placing STOP-LIMIT {side} order for {quantity} {symbol}")
            self.logger.info(f"  Stop Price: {stop_price}, Limit Price: {limit_price}")
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='STOP',
                quantity=quantity,
                price=limit_price,
                stopPrice=stop_price,
                timeInForce='GTC'
            )
            
            self._log_api_response(order)
            self.logger.info(f"[SUCCESS] Stop-Limit Order Placed Successfully!")
            self.logger.info(f"  Order ID: {order['orderId']}")
            self.logger.info(f"  Status: {order['status']}")
            self.logger.info(f"  Stop Price: {order['stopPrice']}")
            self.logger.info(f"  Limit Price: {order['price']}")
            
            return order
            
        except BinanceAPIException as e:
            self._log_error(e)
            self.logger.error(f"[ERROR] Binance API Error: {e}")
            return None
        except Exception as e:
            self._log_error(e)
            self.logger.error(f"[ERROR] Error: {e}")
            return None
            
    def get_open_orders(self, symbol: Optional[str] = None) -> Optional[List[Dict]]:
        """
        Get all open orders.
        
        Args:
            symbol: Optional trading pair to filter by
            
        Returns:
            List of open orders or None on error
        """
        try:
            params = {"symbol": symbol} if symbol else {}
            self._log_api_call("futures_get_open_orders", params)
            
            if symbol:
                orders = self.client.futures_get_open_orders(symbol=symbol)
            else:
                orders = self.client.futures_get_open_orders()
                
            self._log_api_response(orders)
            self.logger.info(f"Found {len(orders)} open order(s)")
            return orders
            
        except BinanceAPIException as e:
            self._log_error(e)
            return None
        except Exception as e:
            self._log_error(e)
            return None
            
    def cancel_order(self, symbol: str, order_id: int) -> Optional[Dict]:
        """
        Cancel an open order.
        
        Args:
            symbol: Trading pair (e.g., 'BTCUSDT')
            order_id: Order ID to cancel
            
        Returns:
            Cancellation response or None on error
        """
        try:
            params = {"symbol": symbol, "orderId": order_id}
            self._log_api_call("futures_cancel_order", params)
            self.logger.info(f"Canceling order {order_id} for {symbol}")
            
            result = self.client.futures_cancel_order(symbol=symbol, orderId=order_id)
            
            self._log_api_response(result)
            self.logger.info(f"[SUCCESS] Order {order_id} canceled successfully")
            return result
            
        except BinanceAPIException as e:
            self._log_error(e)
            self.logger.error(f"[ERROR] Binance API Error: {e}")
            return None
        except Exception as e:
            self._log_error(e)
            self.logger.error(f"[ERROR] Error: {e}")
            return None
            
    def get_order_status(self, symbol: str, order_id: int) -> Optional[Dict]:
        """
        Get status of a specific order.
        
        Args:
            symbol: Trading pair (e.g., 'BTCUSDT')
            order_id: Order ID to check
            
        Returns:
            Order details or None on error
        """
        try:
            params = {"symbol": symbol, "orderId": order_id}
            self._log_api_call("futures_get_order", params)
            
            order = self.client.futures_get_order(symbol=symbol, orderId=order_id)
            
            self._log_api_response(order)
            return order
            
        except BinanceAPIException as e:
            self._log_error(e)
            return None
        except Exception as e:
            self._log_error(e)
            return None
