def validate_inputs(symbol, side, order_type, quantity, price=None):
    """Validates raw user inputs and returns cleanly formatted data types."""
    if not symbol or not isinstance(symbol, str):
        raise ValueError("Symbol must be a valid non-empty string (e.g., BTCUSDT).")
    
    if side.upper() not in ['BUY', 'SELL']:
        raise ValueError("Side must be either 'BUY' or 'SELL'.")
        
    if order_type.upper() not in ['MARKET', 'LIMIT']:
        raise ValueError("Order type must be either 'MARKET' or 'LIMIT'.")
        
    try:
        qty = float(quantity)
        if qty <= 0:
            raise ValueError("Quantity must be greater than 0.")
    except ValueError:
        raise ValueError("Quantity must be a valid numeric value.")
        
    if order_type.upper() == 'LIMIT':
        if price is None:
            raise ValueError("Price is strictly required for LIMIT orders.")
        try:
            prc = float(price)
            if prc <= 0:
                raise ValueError("Price must be greater than 0.")
        except ValueError:
            raise ValueError("Price must be a valid numeric value.")
    else:
        price = None  # Market orders do not accept a target price
    
    return {
        'symbol': symbol.upper().strip(),
        'side': side.upper(),
        'type': order_type.upper(),
        'quantity': qty,
        'price': float(price) if price else None
    }