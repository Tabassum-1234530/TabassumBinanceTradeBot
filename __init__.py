class binance_app:
    def __init__(self, api_key, api_secret):
        self.api_key = api_key
        self.api_secret = api_secret
        self.client = Client(api_key, api_secret)
        self.orders = Orders(self.client)
        self.logging_config = logging_config(self.username, self.password)
        self.validators = validators()
        self.cli = Cli()