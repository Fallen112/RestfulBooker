from endpoints.base_endpoint import Endpoint


class PartialUpdateBooking(Endpoint):
    """Частичное обновление бронирования (PATCH)"""

    def update_by_id(self, booking_id: int, payload: dict, token: str):
        headers = {"Cookie": f"token={token}"}
        self._send_request("PATCH", f"/booking/{booking_id}", json=payload, headers=headers)
        return self