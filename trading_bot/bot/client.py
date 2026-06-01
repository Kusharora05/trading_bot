import time
import hmac
import hashlib
import requests
import logging
from urllib.parse import urlencode

logger = logging.getLogger('trading_bot')

class BinanceFuturesClient:
    BASE_URL = "https://testnet.binancefuture.com"

    def __init__(self, api_key, secret_key):
        # Strip invisible whitespaces/newlines from copy-pasting
        self.api_key = api_key.strip()
        self.secret_key = secret_key.strip()
        self.headers = {
            "X-MBX-APIKEY": self.api_key
        }

    def _get_server_time(self):
        """Fetches the current time directly from the Binance server to prevent clock drift errors."""
        try:
            url = f"{self.BASE_URL}/fapi/v1/time"
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                return response.json().get("serverTime")
        except Exception as e:
            logger.warning(f"Failed to fetch Binance server time: {str(e)}. Falling back to local time.")
        return None

    def send_order(self, validated_data):
        """Sends an authenticated POST request to place a futures order."""
        endpoint = "/fapi/v1/order"
        url = f"{self.BASE_URL}{endpoint}"
        
        server_time = self._get_server_time()
        timestamp = server_time if server_time else int(time.time() * 1000)

        # Build parameter dictionary
        params = {
            "symbol": validated_data['symbol'],
            "side": validated_data['side'],
            "type": validated_data['type'],
            "quantity": validated_data['quantity'],
            "timestamp": timestamp
        }
        
        if validated_data['type'] == 'LIMIT':
            params['price'] = validated_data['price']
            params['timeInForce'] = 'GTC'

        # 1. Convert parameters to a deterministic URL query string
        query_string = urlencode(params)
        
        # 2. Cryptographic Signature Generation
        signature = hmac.new(
            self.secret_key.encode('utf-8'),
            query_string.encode('utf-8'),
            hashlib.sha256
        ).hexdigest()
        
        # 3. Formulate payload directly as the raw POST body data string
        # This completely prevents python-requests from changing encoding cases in transit
        body_data = f"{query_string}&signature={signature}"
        
        headers = self.headers.copy()
        headers['Content-Type'] = 'application/x-www-form-urlencoded'

        logger.info(f"Sending Authenticated POST API Request to {endpoint}")
        
        try:
            # Send payload inside data instead of params or URL query paths
            response = requests.post(url, data=body_data, headers=headers, timeout=10)
            response_json = response.json()
            
            logger.info(f"Received API Response [Status {response.status_code}]: {response_json}")
            
            if response.status_code != 200:
                raise Exception(f"Binance API Error: {response_json.get('msg', 'Unknown Error')} (Code: {response_json.get('code')})")
                
            return response_json
            
        except requests.exceptions.RequestException as e:
            logger.error(f"Network Failure encountered: {str(e)}")
            raise Exception(f"Network failure connecting to Binance Testnet: {str(e)}")
        except Exception as e:
            logger.error(f"Execution Error: {str(e)}")
            raise e