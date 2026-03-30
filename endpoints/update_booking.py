from endpoints.base_endpoint import Endpoint


class UpdateBooking(Endpoint):
    """Полное обновление бронирования (PUT)"""

    def update_by_id(self, booking_id: int, payload: dict, token: str):
        headers = {"Cookie": f"token={token}"}
        self._send_request("PUT", f"/booking/{booking_id}", json=payload, headers=headers)
        return self