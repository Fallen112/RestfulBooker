from endpoints.base_endpoint import Endpoint


class GetBooking(Endpoint):
    """Получение бронирований"""

    def get_all(self, **filters):
        """Получить все бронирования (с фильтрацией)"""
        params = filters if filters else None
        self._send_request("GET", "/booking", params=params)
        return self

    def get_by_id(self, booking_id: int):
        """Получить бронирование по ID"""
        self._send_request("GET", f"/booking/{booking_id}")
        return self

    def get_first_booking_id(self):
        """Получить ID первого бронирования из списка"""
        assert self.response_json is not None, "No response JSON"
        assert isinstance(self.response_json, list), "Response is not a list"
        assert len(self.response_json) > 0, "No bookings found"
        return self.response_json[0]["bookingid"]