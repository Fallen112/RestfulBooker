from endpoints.base_endpoint import Endpoint


class CreateToken(Endpoint):
    """Создание токена для авторизации"""

    def create_token(self, username: str, password: str):
        """Создаёт токен"""
        payload = {
            "username": username,
            "password": password
        }
        self._send_request("POST", "/auth", json=payload)
        return self

    def get_token(self):
        """Возвращает токен из ответа"""
        assert self.response_json is not None, "No response JSON"
        assert "token" in self.response_json, "No token in response"
        return self.response_json["token"]