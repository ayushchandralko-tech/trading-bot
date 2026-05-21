"""
Binance Futures Testnet client wrapper
"""

import os
from binance.client import Client
from binance.exceptions import BinanceAPIException, BinanceOrderException
from dotenv import load_dotenv
from trading_bot.bot.logging_config import logger


class BinanceFuturesClient:
    """
    Wrapper for Binance Futures Testnet API client
    """
    
    TESTNET_URL = "https://testnet.binancefuture.com"
    
    def __init__(self, api_key: str = None, api_secret: str = None):
        """
        Initialize the Binance Futures client.
        
        Args:
            api_key: Binance API key (optional, loads from .env if not provided)
            api_secret: Binance API secret (optional, loads from .env if not provided)
        """
        # Load environment variables from .env file
        load_dotenv()
        
        self.api_key = api_key or os.getenv("BINANCE_API_KEY")
        self.api_secret = api_secret or os.getenv("BINANCE_API_SECRET")
        
        if not self.api_key or not self.api_secret:
            raise ValueError(
                "API credentials not found. "
                "Please set BINANCE_API_KEY and BINANCE_API_SECRET in .env file "
                "or pass them as parameters."
            )
        
        logger.info("Initializing Binance Futures Testnet client")
        
        # Initialize client with testnet configuration
        self.client = Client(
            api_key=self.api_key,
            api_secret=self.api_secret,
            testnet=True
        )
        
        # Override the base URL for futures testnet
        self.client.API_URL = self.TESTNET_URL
        
        logger.info("Binance Futures Testnet client initialized successfully")
    
    def test_connection(self) -> bool:
        """
        Test the connection to Binance Futures Testnet.
        
        Returns:
            True if connection is successful, False otherwise
        """
        try:
            logger.info("Testing connection to Binance Futures Testnet")
            account_info = self.client.futures_account()
            logger.info(f"Connection successful. Account balance: {account_info.get('totalWalletBalance', 'N/A')}")
            return True
        except BinanceAPIException as e:
            logger.error(f"Connection test failed: {e}")
            return False
        except Exception as e:
            logger.error(f"Unexpected error during connection test: {e}")
            return False
    
    def get_account_info(self) -> dict:
        """
        Get account information.
        
        Returns:
            Dictionary with account information
        """
        try:
            logger.info("Fetching account information")
            account_info = self.client.futures_account()
            logger.debug(f"Account info: {account_info}")
            return account_info
        except BinanceAPIException as e:
            logger.error(f"Failed to fetch account info: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error fetching account info: {e}")
            raise
    
    def place_market_order(
        self,
        symbol: str,
        side: str,
        quantity: float
    ) -> dict:
        """
        Place a market order on Binance Futures Testnet.
        
        Args:
            symbol: Trading symbol (e.g., BTCUSDT)
            side: Order side (BUY/SELL)
            quantity: Order quantity
            
        Returns:
            Dictionary with order response
        """
        try:
            logger.info(f"Placing MARKET order: {side} {quantity} {symbol}")
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='MARKET',
                quantity=quantity
            )
            
            logger.info(f"MARKET order placed successfully: {order.get('orderId')}")
            logger.debug(f"Order details: {order}")
            
            return order
            
        except BinanceOrderException as e:
            logger.error(f"Order rejected: {e}")
            raise
        except BinanceAPIException as e:
            logger.error(f"API error placing MARKET order: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error placing MARKET order: {e}")
            raise
    
    def place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float
    ) -> dict:
        """
        Place a limit order on Binance Futures Testnet.
        
        Args:
            symbol: Trading symbol (e.g., BTCUSDT)
            side: Order side (BUY/SELL)
            quantity: Order quantity
            price: Order price
            
        Returns:
            Dictionary with order response
        """
        try:
            logger.info(f"Placing LIMIT order: {side} {quantity} {symbol} @ {price}")
            
            order = self.client.futures_create_order(
                symbol=symbol,
                side=side,
                type='LIMIT',
                quantity=quantity,
                price=price,
                timeInForce='GTC'  # Good Till Cancelled
            )
            
            logger.info(f"LIMIT order placed successfully: {order.get('orderId')}")
            logger.debug(f"Order details: {order}")
            
            return order
            
        except BinanceOrderException as e:
            logger.error(f"Order rejected: {e}")
            raise
        except BinanceAPIException as e:
            logger.error(f"API error placing LIMIT order: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error placing LIMIT order: {e}")
            raise
    
    def get_order_status(self, symbol: str, order_id: int) -> dict:
        """
        Get the status of an order.
        
        Args:
            symbol: Trading symbol
            order_id: Order ID
            
        Returns:
            Dictionary with order status
        """
        try:
            logger.info(f"Fetching order status for order ID: {order_id}")
            order = self.client.futures_get_order(symbol=symbol, orderId=order_id)
            logger.debug(f"Order status: {order}")
            return order
        except BinanceAPIException as e:
            logger.error(f"Failed to fetch order status: {e}")
            raise
        except Exception as e:
            logger.error(f"Unexpected error fetching order status: {e}")
            raise
