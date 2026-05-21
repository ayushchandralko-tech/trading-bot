"""
Input validation for trading bot parameters
"""

from typing import Optional
from trading_bot.bot.logging_config import logger


class ValidationError(Exception):
    """Custom exception for validation errors"""
    pass


def validate_symbol(symbol: str) -> str:
    """
    Validate trading symbol format.
    
    Args:
        symbol: Trading symbol (e.g., BTCUSDT)
        
    Returns:
        Validated symbol in uppercase
        
    Raises:
        ValidationError: If symbol is invalid
    """
    if not symbol:
        raise ValidationError("Symbol cannot be empty")
    
    symbol = symbol.upper().strip()
    
    if len(symbol) < 6 or len(symbol) > 20:
        raise ValidationError(f"Invalid symbol length: {symbol}")
    
    if not symbol.endswith("USDT"):
        raise ValidationError(f"Symbol must end with USDT: {symbol}")
    
    logger.debug(f"Symbol validated: {symbol}")
    return symbol


def validate_side(side: str) -> str:
    """
    Validate order side.
    
    Args:
        side: Order side (BUY/SELL)
        
    Returns:
        Validated side in uppercase
        
    Raises:
        ValidationError: If side is invalid
    """
    if not side:
        raise ValidationError("Side cannot be empty")
    
    side = side.upper().strip()
    
    if side not in ["BUY", "SELL"]:
        raise ValidationError(f"Invalid side: {side}. Must be BUY or SELL")
    
    logger.debug(f"Side validated: {side}")
    return side


def validate_order_type(order_type: str) -> str:
    """
    Validate order type.
    
    Args:
        order_type: Order type (MARKET/LIMIT)
        
    Returns:
        Validated order type in uppercase
        
    Raises:
        ValidationError: If order type is invalid
    """
    if not order_type:
        raise ValidationError("Order type cannot be empty")
    
    order_type = order_type.upper().strip()
    
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValidationError(f"Invalid order type: {order_type}. Must be MARKET or LIMIT")
    
    logger.debug(f"Order type validated: {order_type}")
    return order_type


def validate_quantity(quantity: str) -> float:
    """
    Validate order quantity.
    
    Args:
        quantity: Order quantity as string
        
    Returns:
        Validated quantity as float
        
    Raises:
        ValidationError: If quantity is invalid
    """
    if not quantity:
        raise ValidationError("Quantity cannot be empty")
    
    try:
        qty = float(quantity)
    except ValueError:
        raise ValidationError(f"Invalid quantity format: {quantity}")
    
    if qty <= 0:
        raise ValidationError(f"Quantity must be positive: {quantity}")
    
    logger.debug(f"Quantity validated: {qty}")
    return qty


def validate_price(price: Optional[str], order_type: str) -> Optional[float]:
    """
    Validate order price (required for LIMIT orders).
    
    Args:
        price: Order price as string
        order_type: Order type (MARKET/LIMIT)
        
    Returns:
        Validated price as float, or None for MARKET orders
        
    Raises:
        ValidationError: If price is invalid or missing for LIMIT orders
    """
    if order_type == "MARKET":
        if price:
            logger.warning(f"Price provided for MARKET order will be ignored: {price}")
        return None
    
    if order_type == "LIMIT":
        if not price:
            raise ValidationError("Price is required for LIMIT orders")
        
        try:
            price_float = float(price)
        except ValueError:
            raise ValidationError(f"Invalid price format: {price}")
        
        if price_float <= 0:
            raise ValidationError(f"Price must be positive: {price}")
        
        logger.debug(f"Price validated: {price_float}")
        return price_float
    
    return None


def validate_order_inputs(
    symbol: str,
    side: str,
    order_type: str,
    quantity: str,
    price: Optional[str] = None
) -> dict:
    """
    Validate all order inputs.
    
    Args:
        symbol: Trading symbol
        side: Order side
        order_type: Order type
        quantity: Order quantity
        price: Order price (optional for MARKET)
        
    Returns:
        Dictionary with validated parameters
        
    Raises:
        ValidationError: If any validation fails
    """
    logger.info("Validating order inputs")
    
    validated_symbol = validate_symbol(symbol)
    validated_side = validate_side(side)
    validated_order_type = validate_order_type(order_type)
    validated_quantity = validate_quantity(quantity)
    validated_price = validate_price(price, validated_order_type)
    
    result = {
        "symbol": validated_symbol,
        "side": validated_side,
        "order_type": validated_order_type,
        "quantity": validated_quantity,
        "price": validated_price
    }
    
    logger.info(f"Order inputs validated successfully: {result}")
    return result
