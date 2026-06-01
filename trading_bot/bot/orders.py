import logging
from bot.client import BinanceFuturesClient
from bot.validators import validate_inputs

logger = logging.getLogger('trading_bot')

def execute_order(api_key, secret_key, symbol, side, order_type, quantity, price=None):
    """Orchestrates validation, log streaming, and printing execution output."""
    print("\n" + "="*50)
    print(" ORDER REQUEST SUMMARY")
    print("="*50)
    print(f"Symbol:     {symbol.upper()}")
    print(f"Side:       {side.upper()}")
    print(f"Type:       {order_type.upper()}")
    print(f"Quantity:   {quantity}")
    if price:
        print(f"Price:      {price}")
    print("="*50)

    try:
        # Step 1: Validate input fields
        validated_data = validate_inputs(symbol, side, order_type, quantity, price)
        
        # Step 2: Initialize client and dispatch requests
        client = BinanceFuturesClient(api_key, secret_key)
        response = client.send_order(validated_data)
        
        # Step 3: Parse response metrics for user confirmation
        print("\n🚀 SUCCESS: Order Placed Successfully!")
        print("-" * 50)
        print(f"Order ID:      {response.get('orderId')}")
        print(f"Status:        {response.get('status')}")
        print(f"Executed Qty:  {response.get('executedQty')}")
        print(f"Avg Price:     {response.get('avgPrice', 'N/A')}")
        print("="*50 + "\n")
        return response

    except Exception as e:
        print(f"\n❌ FAILURE: {str(e)}")
        print("="*50 + "\n")
        raise e