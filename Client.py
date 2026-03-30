class Client:
    def __init__(self, api_key, api_secret):
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = 'https://testnet.binancefuture.com'
        self.headers = {'X-MBX-APIKEY': self.api_key}
    def get_account_balance(self):
        response = requests.get(
            f'{self.base_url}/fapi/v1/balance',
            headers=self.headers
        )
        response.raise_for_status()
        return response.json()  # Assuming the response is JSON
    def get_account_info(self):
        response = requests.get(
            f'{self.base_url}/fapi/v1/account',
            headers=self.headers
        )