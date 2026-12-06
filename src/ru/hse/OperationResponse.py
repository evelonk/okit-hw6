import base64
from typing import Any, ClassVar

from javaobj import JavaClass, JavaObject, dumps, loads


class _JavaScalar(JavaObject):
    value: object


class OperationResponse:
    SUCCEED = 0
    ALREADY_LOGGED = 1
    NOT_LOGGED = 2
    NO_USER_INCORRECT_PASSWORD = 3
    INCORRECT_RESPONSE = 4
    UNDEFINED_ERROR = 5
    INCORRECT_SESSION = 6
    NO_MONEY = 7
    ENCODING_ERROR = 8
    ALREADY_INITIATED = 9
    NULL_ARGUMENT = 10
    CONNECTION_ERROR = 11

    NOT_LOGGED_RESPONSE: ClassVar["OperationResponse"]
    INCORRECT_SESSION_RESPONSE: ClassVar["OperationResponse"]
    CONNECTION_ERROR_RESPONSE: ClassVar["OperationResponse"]

    def __init__(self, code: int, body: Any = None) -> None:
        self.code = code
        self.body = body

    def to_result_string(self) -> str:
        sb = str(self.code)
        if self.body is not None:
            if isinstance(self.body, OperationResponse):
                sb += "|3|" + self.body.to_result_string()
            elif isinstance(self.body, str):
                sb += "|1|" + self.body
            else:
                sb += "|2|" + self._response_to_string(self.body)
        return sb

    @classmethod
    def from_string(cls, string: str) -> "OperationResponse":
        try:
            parts = string.split("|", maxsplit=2)
            if len(parts) == 1 and (code := int(string)) >= 0:
                return cls(code)
            if len(parts) == 3:
                code_str, mode, payload = parts
                return cls(int(code_str), cls._decode_body(int(mode), payload))
        except (ValueError, RuntimeError):
            return cls(cls.UNDEFINED_ERROR, string)
        return cls(cls.UNDEFINED_ERROR, string)

    @classmethod
    def _decode_body(cls, mode: int, payload: str) -> Any:
        if mode == 1:
            return payload
        if mode == 2:
            return cls._response_from_string(payload)
        if mode == 3:
            return cls.from_string(payload)
        raise ValueError(f"Unknown response body mode: {mode}")

    @classmethod
    def code_to_error_message(cls, code: int) -> str:
        messages = {
            cls.SUCCEED: "SUCCEED",
            cls.ALREADY_LOGGED: "ALREADY LOGGED OR REGISTERED",
            cls.NOT_LOGGED: "NOT LOGGED",
            cls.NO_USER_INCORRECT_PASSWORD: "INCORRECT PASSWORD OR NO SUCH USER",
            cls.INCORRECT_RESPONSE: "INCORRECT RESPONCE",
            cls.UNDEFINED_ERROR: "UNDEFINED ERROR",
            cls.INCORRECT_SESSION: "INCORRECT SESSION NUMBER",
            cls.NO_MONEY: "NOT ENOUGH MONEYS ON BALANCE",
            cls.ENCODING_ERROR: "ENCODING CANNOT BE MADE",
            cls.ALREADY_INITIATED: "ACCOUNT WAS ALREADY INITIATED",
            cls.NULL_ARGUMENT: "Null argument is prohibited",
            cls.CONNECTION_ERROR: "No connection to server",
        }
        return messages.get(code, f"CODE_{code}")

    def __str__(self) -> str:
        sb = self.code_to_error_message(self.code)
        if self.body is not None:
            sb += f"[{str(self.body)}]"
        return sb

    @staticmethod
    def _response_to_string(obj: object) -> str:
        formats: dict[type[object], tuple[str, int, str]] = {
            bool: ("Boolean", -3665804199014368530, "Z"),
            int: ("Long", 4290774380558885855, "J"),
            float: ("Double", -9172774392245257468, "D"),
        }
        try:
            name, uid, field_type = formats[type(obj)]
            desc = JavaClass()
            desc.name = f"java.lang.{name}"
            desc.serialVersionUID = uid
            desc.flags = 2
            desc.fields_names = ["value"]
            desc.fields_types = [field_type]
            if type(obj) is not bool:
                number = JavaClass()
                number.name = "java.lang.Number"
                number.serialVersionUID = -8742448824652078965
                number.flags = desc.flags
                desc.superclass = number
            boxed = _JavaScalar()
            boxed.classdesc = desc
            boxed.value = obj
            return base64.b64encode(dumps(boxed)).decode("ascii")
        except (KeyError, ValueError, OverflowError, TypeError) as error:
            raise RuntimeError(f"Serialization error: {error}") from error

    @staticmethod
    def _response_from_string(string: str) -> Any:
        try:
            data = base64.b64decode(string, validate=True)
            return loads(data).value
        except Exception as error:
            raise RuntimeError(f"Deserialization error: {error}") from error


OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(OperationResponse.NOT_LOGGED)
OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(
    OperationResponse.INCORRECT_SESSION
)
OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(
    OperationResponse.CONNECTION_ERROR
)
