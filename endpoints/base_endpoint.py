import requests


class Endpoint:
    def __init__(self, base_url="https://restful-booker.herokuapp.com"):
        self.base_url = base_url.rstrip('/')
        self.response = None
        self.response_json = None
        self.status_code = None

    def _send_request(self, method: str, endpoint: str, **kwargs):
        url = f"{self.base_url}{endpoint}"
        self.response = requests.request(method, url, **kwargs)
        self.status_code = self.response.status_code

        try:
            self.response_json = self.response.json()
        except:
            self.response_json = None

        return self.response


    def check_response_is_200(self):
        assert self.status_code == 200, f"Expected 200, got {self.status_code}"

    def check_response_is_201(self):
        assert self.status_code == 201, f"Expected 201, got {self.status_code}"

    def check_response_is_400(self):
        assert self.status_code == 400, f"Expected 400, got {self.status_code}"

    def check_response_is_403(self):
        assert self.status_code == 403, f"Expected 403, got {self.status_code}"

    def check_response_is_404(self):
        assert self.status_code == 404, f"Expected 404, got {self.status_code}"