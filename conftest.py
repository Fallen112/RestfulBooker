import pytest
from endpoints.create_token import CreateToken
from endpoints.create_booking import CreateBooking
from endpoints.delete_booking import DeleteBooking
from data.booking_data import valid_booking_payload


@pytest.fixture
def auth_token():
    """Создаёт и возвращает токен"""
    token_endpoint = CreateToken()
    token_endpoint.create_token("admin", "password123")
    token_endpoint.check_response_is_200()
    return token_endpoint.get_token()


@pytest.fixture
def created_booking_id(auth_token):
    """Создаёт бронирование и возвращает его ID, после теста удаляет"""
    create = CreateBooking()
    create.create_booking(valid_booking_payload())
    create.check_response_is_200()
    booking_id = create.get_booking_id()

    yield booking_id

    delete = DeleteBooking()
    delete.delete_by_id(booking_id, auth_token)