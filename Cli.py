class Cli:
    def __init__(self):
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = 'https://testnet.binancefuture.com'
        self.headers = {'X-MBX-APIKEY': self.api_key}