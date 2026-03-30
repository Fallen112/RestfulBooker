def valid_booking_payload():
    """Валидные данные для создания бронирования"""
    return {
        "firstname": "Test",
        "lastname": "User",
        "totalprice": 150,
        "depositpaid": True,
        "bookingdates": {
            "checkin": "2025-04-01",
            "checkout": "2025-04-07"
        },
        "additionalneeds": "Breakfast"
    }


def updated_booking_payload():
    """Данные для обновления бронирования"""
    return {
        "firstname": "Updated",
        "lastname": "Name",
        "totalprice": 200,
        "depositpaid": False,
        "bookingdates": {
            "checkin": "2025-05-01",
            "checkout": "2025-05-10"
        }
    }


def partial_updated_payload():
    """Данные для частичного обновления"""
    return {
        "firstname": "Partial",
        "lastname": "Update"
    }