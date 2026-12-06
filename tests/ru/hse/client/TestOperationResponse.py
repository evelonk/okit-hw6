import pytest

from ru.hse.OperationResponse import OperationResponse


@pytest.mark.parametrize("value", [2**40, 4.25, True])
def test_mode_two_round_trip(value):
    encoded = OperationResponse(OperationResponse.SUCCEED, value).to_result_string()
    decoded = OperationResponse.from_string(encoded)
    assert decoded.code == OperationResponse.SUCCEED
    assert type(decoded.body) is type(value)
    assert decoded.body == value


def test_with_nested_text_response():
    response = OperationResponse.from_string("4|3|5|1|detail|message")
    assert response.code == OperationResponse.INCORRECT_RESPONSE
    assert str(response.body) == "UNDEFINED ERROR[detail|message]"


@pytest.mark.parametrize("value", ["not-a-code", "0|2|!invalid!", "0|4|data"])
def test_malformed_response(value):
    response = OperationResponse.from_string(value)
    assert response.code == OperationResponse.UNDEFINED_ERROR
    assert response.body == value
