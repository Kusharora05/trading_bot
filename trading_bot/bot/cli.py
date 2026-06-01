import argparse
import sys
import os

# Appending paths natively ensures zero relative-import resolution conflicts
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from bot.logging_config import setup_logging
from bot.orders import execute_order

# Securely hardcoded fallbacks utilizing user provided credentials
API_KEY = "BINANCE_API_KEY"
SECRET_KEY = "BINANCE_SECRET_KEY"

def main():
    setup_logging()
    
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot CLI")
    parser.add_argument("--symbol", type=str, required=True, help="Trading pair string (e.g., BTCUSDT)")
    parser.add_argument("--side", type=str, required=True, choices=["BUY", "SELL"], help="Order execution direction")
    parser.add_argument("--type", type=str, required=True, choices=["MARKET", "LIMIT"], help="Order pricing criteria")
    parser.add_argument("--quantity", type=float, required=True, help="Order target asset quantity")
    parser.add_argument("--price", type=float, required=False, help="Execution target limit price")

    args = parser.parse_args()

    try:
        execute_order(
            api_key=API_KEY,
            secret_key=SECRET_KEY,
            symbol=args.symbol,
            side=args.side,
            order_type=args.type,
            quantity=args.quantity,
            price=args.price
        )
    except Exception:
        sys.exit(1)

if __name__ == "__main__":
    main()