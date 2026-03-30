from endpoints.create_token import CreateToken


def test_create_token_valid():
    token = CreateToken()
    token.create_token("admin", "password123")
    token.check_response_is_200()
    assert token.get_token() is not None
    assert len(token.get_token()) > 0


def test_create_token_invalid_password():
    token = CreateToken()
    token.create_token("admin", "wrongpassword")
    token.check_response_is_200()
    assert "token" not in token.response_json


def test_create_token_invalid_username():
    token = CreateToken()
    token.create_token("wronguser", "password123")
    token.check_response_is_200()
    assert "token" not in token.response_json


def test_create_token_empty_payload():
    token = CreateToken()
    token._send_request("POST", "/auth", json={})
    token.check_response_is_200()
    assert "token" not in token.response_json