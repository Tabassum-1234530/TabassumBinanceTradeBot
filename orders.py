class orders:
    def __init__(self, client):
        self.client = client
        self.base_url = 'https://testnet.binancefuture.com'
        self.headers = {'X-MBX-APIKEY': self.client.api_key}
    def get_open_orders(self, symbol):
        response = requests.get(
            f'{self.base_url}/fapi/v1/openOrders',
            params={'symbol': symbol},
            headers=self.headers
        )
        response.raise_for_status()
        return response.json()  # Assuming the response is JSON
    def cancel_order(self, symbol, orderId):
        response = requests.delete(
            f'{self.base_url}/fapi/v1/order',
            params={'symbol': symbol, 'orderId': orderId},
            headers=self.headers
        )
        response.raise_for_status()
        return response.json()  # Assuming the response is JSON
    def place_market_order(self, symbol, side, quantity):
        response = requests.post(
            f'{self.base_url}/fapi/v1/order',
            json={
                'symbol': symbol,
                'side': side,
                'type': 'MARKET',
                'quantity': quantity
            },
            headers=self.headers
        )
        response.raise_for_status()
        return response.json()  # Assuming the response is JSON
    def place_limit_order(self, symbol, side, quantity, price):
        response = requests.post(
            f'{self.base_url}/fapi/v1/order',
            json={
                'symbol': symbol,
                'side': side,
                'type': 'LIMIT',
                'quantity': quantity,
                'price': price
            },
            headers=self.headers
        )
    def cancel_all_orders(self, symbol):
        response = requests.delete(
            f'{self.base_url}/fapi/v1/allOpenOrders',
            params={'symbol': symbol},
            headers=self.headers
        )
        response.raise_for_status()
        return response.json()  # Assuming the response is JSON 