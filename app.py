"""
Flask web UI for the trading bot
"""

from flask import Flask, render_template, request, jsonify
from trading_bot.bot.client import BinanceFuturesClient
from trading_bot.bot.orders import OrderManager
from trading_bot.bot.validators import validate_order_inputs, ValidationError
from trading_bot.bot.logging_config import logger

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'


# Initialize client (will be loaded from .env)
client = None
order_manager = None


def get_client():
    """Get or initialize the Binance client"""
    global client, order_manager
    if client is None:
        try:
            client = BinanceFuturesClient()
            order_manager = OrderManager(client)
            logger.info("Web UI: Binance client initialized")
        except Exception as e:
            logger.error(f"Web UI: Failed to initialize client: {e}")
            raise
    return client, order_manager


@app.route('/')
def index():
    """Render the main page"""
    return render_template('index.html')


@app.route('/api/test-connection', methods=['POST'])
def test_connection():
    """Test connection to Binance Futures Testnet"""
    try:
        client, _ = get_client()
        success = client.test_connection()
        if success:
            account_info = client.get_account_info()
            return jsonify({
                'success': True,
                'message': 'Connection successful',
                'balance': account_info.get('totalWalletBalance', 'N/A')
            })
        else:
            return jsonify({
                'success': False,
                'message': 'Connection failed'
            }), 500
    except Exception as e:
        logger.error(f"Web UI: Connection test failed: {e}")
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500


@app.route('/api/place-order', methods=['POST'])
def place_order():
    """Place an order via the web UI"""
    try:
        data = request.get_json()
        
        # Validate inputs
        validated_params = validate_order_inputs(
            symbol=data.get('symbol'),
            side=data.get('side'),
            order_type=data.get('order_type'),
            quantity=data.get('quantity'),
            price=data.get('price') if data.get('order_type') == 'LIMIT' else None
        )
        
        # Get client and place order
        _, order_manager = get_client()
        response = order_manager.place_order(
            symbol=validated_params['symbol'],
            side=validated_params['side'],
            order_type=validated_params['order_type'],
            quantity=validated_params['quantity'],
            price=validated_params['price']
        )
        
        return jsonify({
            'success': True,
            'message': 'Order placed successfully',
            'order': response
        })
        
    except ValidationError as e:
        logger.error(f"Web UI: Validation error: {e}")
        return jsonify({
            'success': False,
            'message': f'Validation error: {str(e)}'
        }), 400
        
    except Exception as e:
        logger.error(f"Web UI: Order placement failed: {e}")
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500


@app.route('/api/account-info', methods=['GET'])
def account_info():
    """Get account information"""
    try:
        client, _ = get_client()
        info = client.get_account_info()
        return jsonify({
            'success': True,
            'account': info
        })
    except Exception as e:
        logger.error(f"Web UI: Failed to get account info: {e}")
        return jsonify({
            'success': False,
            'message': str(e)
        }), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
