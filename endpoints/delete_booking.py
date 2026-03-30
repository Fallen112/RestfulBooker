from endpoints.base_endpoint import Endpoint


class DeleteBooking(Endpoint):
    """Удаление бронирования"""

    def delete_by_id(self, booking_id: int, token: str):
        headers = {"Cookie": f"token={token}"}
        self._send_request("DELETE", f"/booking/{booking_id}", headers=headers)
        return self