"""
CLI entry point for the trading bot
"""

import argparse
import sys
from trading_bot.bot.client import BinanceFuturesClient
from trading_bot.bot.orders import OrderManager
from trading_bot.bot.validators import validate_order_inputs, ValidationError
from trading_bot.bot.logging_config import logger


def parse_arguments():
    """
    Parse command line arguments.
    
    Returns:
        Parsed arguments namespace
    """
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Place a MARKET BUY order
  python -m trading_bot.bot.cli BTCUSDT BUY MARKET 0.001
  
  # Place a LIMIT SELL order
  python -m trading_bot.bot.cli BTCUSDT SELL LIMIT 0.001 --price 50000
        """
    )
    
    parser.add_argument(
        "symbol",
        help="Trading symbol (e.g., BTCUSDT)"
    )
    
    parser.add_argument(
        "side",
        help="Order side (BUY or SELL)"
    )
    
    parser.add_argument(
        "order_type",
        help="Order type (MARKET or LIMIT)"
    )
    
    parser.add_argument(
        "quantity",
        help="Order quantity"
    )
    
    parser.add_argument(
        "--price",
        help="Order price (required for LIMIT orders)",
        default=None
    )
    
    parser.add_argument(
        "--api-key",
        help="Binance API key (optional, reads from .env if not provided)",
        default=None
    )
    
    parser.add_argument(
        "--api-secret",
        help="Binance API secret (optional, reads from .env if not provided)",
        default=None
    )
    
    parser.add_argument(
        "--test-connection",
        help="Test connection to Binance Futures Testnet without placing an order",
        action="store_true"
    )
    
    return parser.parse_args()


def main():
    """
    Main entry point for the CLI application.
    """
    try:
        args = parse_arguments()
        
        # Initialize Binance client
        logger.info("Initializing trading bot")
        client = BinanceFuturesClient(
            api_key=args.api_key,
            api_secret=args.api_secret
        )
        
        # Test connection if requested
        if args.test_connection:
            logger.info("Testing connection to Binance Futures Testnet")
            if client.test_connection():
                print("✓ Connection to Binance Futures Testnet successful!")
                return 0
            else:
                print("✗ Connection to Binance Futures Testnet failed!")
                return 1
        
        # Validate order inputs
        try:
            validated_params = validate_order_inputs(
                symbol=args.symbol,
                side=args.side,
                order_type=args.order_type,
                quantity=args.quantity,
                price=args.price
            )
        except ValidationError as e:
            logger.error(f"Validation error: {e}")
            print(f"\n✗ Input validation failed: {e}\n")
            return 1
        
        # Initialize order manager
        order_manager = OrderManager(client)
        
        # Print order summary
        order_manager.print_order_summary(validated_params)
        
        # Place the order
        try:
            response = order_manager.place_order(
                symbol=validated_params['symbol'],
                side=validated_params['side'],
                order_type=validated_params['order_type'],
                quantity=validated_params['quantity'],
                price=validated_params['price']
            )
            
            # Print order response
            order_manager.print_order_response(response)
            order_manager.print_success_message(validated_params['order_type'])
            
            logger.info("Order placement completed successfully")
            return 0
            
        except Exception as e:
            logger.error(f"Order placement failed: {e}")
            order_manager.print_error_message(e)
            return 1
            
    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        print(f"\n✗ Configuration error: {e}\n")
        print("Please ensure your API credentials are set in the .env file or passed as arguments.\n")
        return 1
        
    except KeyboardInterrupt:
        logger.info("Operation cancelled by user")
        print("\n\nOperation cancelled by user.\n")
        return 130
        
    except Exception as e:
        logger.error(f"Unexpected error: {e}")
        print(f"\n✗ Unexpected error: {e}\n")
        return 1


if __name__ == "__main__":
    sys.exit(main())
