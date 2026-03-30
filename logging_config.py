class logging_config:
    def __init__(self, username, password):
        self.username = username
        self.password = password
        self.base_url = 'https://testnet.binancefuture.com'
        self.headers = {'X-MBX-APIKEY': self.client.api_key}
    def login(self):
    
        try:
            response = requests.post(
                f'{self.base_url}/fapi/v1/auth',
                json={
                    'username': self.username,
                    'password': self.password
                },
                headers=self.headers
            )
            response.raise_for_status()
        return response.json()  # Assuming the response is JSON
    def logout(self):
        self.response = response
        try:
            response = requests.post(
                f'{self.base_url}/fapi/v1/logout',
                headers=self.headers
            )
        response.raise_for_status()
        return response.json()  # Assuming the response is JSON
    def get_user_info(self):
        self.response = response
        try:
            response = requests.get(
                f'{self.base_url}/fapi/v1/account',
                headers=self.headers
            )
        response.raise_for_status()
        return response.json()  # Assuming the response is JSON
    def update_password(self, new_password):
        self.response = response
        try:
            response = requests.post(
                f'{self.base_url}/fapi/v1/account',
                json={
                    'new_password': new_password
                },
                headers=self.headers
            )
            response.raise_for_status()
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 400:
                response = e.response.json()
                turn response.json()  # Assuming the response is JSON
            else:
                raise e
        return response.json()  # Assuming the response is JSON
    def update_email(self, new_email):
        self.response = response
        try:
            response = requests.post(
                f'{self.base_url}/fapi/v1/account',
                json={
                    'new_email': new_email
                },
                headers=self.headers
            )
            response.raise_for_status()
        except requests.exceptions.HTTPError as e:
            if e.response.status_code == 400:
                response = e.response.json()
                turn response.json()
            else:
                raise e
        return response.json()  # Assuming the response is JSON