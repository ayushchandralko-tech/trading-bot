"""
Order placement logic for trading bot
"""

from typing import Dict, Any
from trading_bot.bot.client import BinanceFuturesClient
from trading_bot.bot.logging_config import logger


class OrderManager:
    """
    Manages order placement and tracking
    """
    
    def __init__(self, client: BinanceFuturesClient):
        """
        Initialize the order manager.
        
        Args:
            client: Binance Futures client instance
        """
        self.client = client
        logger.info("Order manager initialized")
    
    def place_order(
        self,
        symbol: str,
        side: str,
        order_type: str,
        quantity: float,
        price: float = None
    ) -> Dict[str, Any]:
        """
        Place an order based on the specified parameters.
        
        Args:
            symbol: Trading symbol (e.g., BTCUSDT)
            side: Order side (BUY/SELL)
            order_type: Order type (MARKET/LIMIT)
            quantity: Order quantity
            price: Order price (required for LIMIT orders)
            
        Returns:
            Dictionary with order response details
        """
        logger.info(f"Preparing to place order: {side} {order_type} {quantity} {symbol}")
        
        if order_type == "MARKET":
            return self._place_market_order(symbol, side, quantity)
        elif order_type == "LIMIT":
            if price is None:
                raise ValueError("Price is required for LIMIT orders")
            return self._place_limit_order(symbol, side, quantity, price)
        else:
            raise ValueError(f"Unsupported order type: {order_type}")
    
    def _place_market_order(
        self,
        symbol: str,
        side: str,
        quantity: float
    ) -> Dict[str, Any]:
        """
        Place a market order.
        
        Args:
            symbol: Trading symbol
            side: Order side
            quantity: Order quantity
            
        Returns:
            Dictionary with order response
        """
        try:
            order = self.client.place_market_order(symbol, side, quantity)
            return self._format_order_response(order)
        except Exception as e:
            logger.error(f"Failed to place MARKET order: {e}")
            raise
    
    def _place_limit_order(
        self,
        symbol: str,
        side: str,
        quantity: float,
        price: float
    ) -> Dict[str, Any]:
        """
        Place a limit order.
        
        Args:
            symbol: Trading symbol
            side: Order side
            quantity: Order quantity
            price: Order price
            
        Returns:
            Dictionary with order response
        """
        try:
            order = self.client.place_limit_order(symbol, side, quantity, price)
            return self._format_order_response(order)
        except Exception as e:
            logger.error(f"Failed to place LIMIT order: {e}")
            raise
    
    def _format_order_response(self, order: Dict[str, Any]) -> Dict[str, Any]:
        """
        Format the order response for display.
        
        Args:
            order: Raw order response from Binance
            
        Returns:
            Formatted order response
        """
        formatted = {
            "orderId": order.get("orderId"),
            "symbol": order.get("symbol"),
            "side": order.get("side"),
            "type": order.get("type"),
            "quantity": order.get("origQty"),
            "price": order.get("price"),
            "status": order.get("status"),
            "executedQty": order.get("executedQty", "0"),
            "avgPrice": order.get("avgPrice", "0"),
            "transactTime": order.get("transactTime"),
            "clientOrderId": order.get("clientOrderId")
        }
        
        logger.debug(f"Formatted order response: {formatted}")
        return formatted
    
    def print_order_summary(self, order_params: Dict[str, Any]):
        """
        Print a summary of the order request.
        
        Args:
            order_params: Dictionary with order parameters
        """
        print("\n" + "="*60)
        print("ORDER REQUEST SUMMARY")
        print("="*60)
        print(f"Symbol:     {order_params['symbol']}")
        print(f"Side:       {order_params['side']}")
        print(f"Type:       {order_params['order_type']}")
        print(f"Quantity:   {order_params['quantity']}")
        if order_params['price']:
            print(f"Price:      {order_params['price']}")
        print("="*60 + "\n")
    
    def print_order_response(self, response: Dict[str, Any]):
        """
        Print the order response details.
        
        Args:
            response: Formatted order response
        """
        print("\n" + "="*60)
        print("ORDER RESPONSE")
        print("="*60)
        print(f"Order ID:       {response['orderId']}")
        print(f"Symbol:         {response['symbol']}")
        print(f"Side:           {response['side']}")
        print(f"Type:           {response['type']}")
        print(f"Quantity:       {response['quantity']}")
        if response['price'] and response['price'] != '0':
            print(f"Price:          {response['price']}")
        print(f"Status:         {response['status']}")
        print(f"Executed Qty:   {response['executedQty']}")
        if response['avgPrice'] and response['avgPrice'] != '0':
            print(f"Avg Price:      {response['avgPrice']}")
        print(f"Client Order ID: {response['clientOrderId']}")
        print("="*60 + "\n")
    
    def print_success_message(self, order_type: str):
        """
        Print a success message.
        
        Args:
            order_type: Type of order placed
        """
        print(f"✓ {order_type} order placed successfully!\n")
    
    def print_error_message(self, error: Exception):
        """
        Print an error message.
        
        Args:
            error: Exception that occurred
        """
        print(f"\n✗ Order placement failed: {error}\n")
