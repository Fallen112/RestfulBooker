import pytest
from endpoints.create_booking import CreateBooking
from endpoints.get_booking import GetBooking
from endpoints.update_booking import UpdateBooking
from endpoints.partial_update_booking import PartialUpdateBooking
from endpoints.delete_booking import DeleteBooking
from data.booking_data import valid_booking_payload, updated_booking_payload, partial_updated_payload


def test_create_booking():
    """Тест: создание бронирования"""
    create = CreateBooking()
    create.create_booking(valid_booking_payload())
    create.check_response_is_200()
    assert create.get_booking_id() > 0

    booking = create.get_booking_data()
    assert booking["firstname"] == "Test"
    assert booking["lastname"] == "User"


def test_get_all_bookings():
    """Тест: получение всех бронирований"""
    get_all = GetBooking()
    get_all.get_all()
    get_all.check_response_is_200()
    assert isinstance(get_all.response_json, list)
    assert len(get_all.response_json) > 0


def test_get_booking_by_id(created_booking_id):
    """Тест: получение бронирования по ID"""
    get = GetBooking()
    get.get_by_id(created_booking_id)
    get.check_response_is_200()
    assert get.response_json["firstname"] == "Test"


def test_get_booking_not_found():
    """Тест: получение несуществующего бронирования"""
    get = GetBooking()
    get.get_by_id(999999)
    get.check_response_is_404()


def test_update_booking(created_booking_id, auth_token):
    """Тест: полное обновление бронирования"""
    update = UpdateBooking()
    update.update_by_id(created_booking_id, updated_booking_payload(), auth_token)
    update.check_response_is_200()
    assert update.response_json["firstname"] == "Updated"
    assert update.response_json["lastname"] == "Name"


def test_partial_update_booking(created_booking_id, auth_token):
    """Тест: частичное обновление бронирования"""
    partial = PartialUpdateBooking()
    partial.update_by_id(created_booking_id, partial_updated_payload(), auth_token)
    partial.check_response_is_200()
    assert partial.response_json["firstname"] == "Partial"
    assert partial.response_json["lastname"] == "Update"


def test_delete_booking(auth_token):
    """Тест: удаление бронирования"""
    # Сначала создаём
    create = CreateBooking()
    create.create_booking(valid_booking_payload())
    create.check_response_is_200()
    booking_id = create.get_booking_id()

    # Потом удаляем
    delete = DeleteBooking()
    delete.delete_by_id(booking_id, auth_token)
    delete.check_response_is_201()

    # Проверяем, что удалилось
    get = GetBooking()
    get.get_by_id(booking_id)
    get.check_response_is_404()


def test_update_booking_without_token(created_booking_id):
    """Тест: обновление без токена (должно вернуть 403)"""
    update = UpdateBooking()
    # Не передаём токен, вызываем напрямую
    update._send_request("PUT", f"/booking/{created_booking_id}", json=updated_booking_payload())
    update.check_response_is_403()


def test_delete_booking_without_token(created_booking_id):
    """Тест: удаление без токена (должно вернуть 403)"""
    delete = DeleteBooking()
    delete._send_request("DELETE", f"/booking/{created_booking_id}")
    delete.check_response_is_403()