from endpoints.base_endpoint import Endpoint


class CreateBooking(Endpoint):
    """Создание нового бронирования"""

    def create_booking(self, payload):
        self._send_request("POST", "/booking", json=payload)
        return self

    def get_booking_id(self):
        assert self.response_json is not None, "No response JSON"
        assert "bookingid" in self.response_json, "No bookingid in response"
        return self.response_json["bookingid"]

    def get_booking_data(self):
        assert self.response_json is not None, "No response JSON"
        assert "booking" in self.response_json, "No booking in response"
        return self.response_json["booking"]