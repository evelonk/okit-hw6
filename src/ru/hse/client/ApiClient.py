import re

import requests
from icmplib import ICMPLibError, ping as icmp_ping
from requests.exceptions import ConnectionError, RequestException, Timeout

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationResponse import OperationResponse


class ApiClient(IAccountDataSource, IAuthorizationSource):
    def __init__(self, url: str) -> None:
        self.connection_uri = url

    def _post(
        self, route: str, data: dict[str, str | int | float]
    ) -> OperationResponse:
        try:
            response = requests.post(
                f"{self.connection_uri}{route}", json=data, timeout=5
            )
            response.raise_for_status()
        except (ConnectionError, Timeout) as error:
            return OperationResponse(OperationResponse.CONNECTION_ERROR, str(error))
        except (RequestException, ValueError) as error:
            return OperationResponse(OperationResponse.UNDEFINED_ERROR, str(error))
        return OperationResponse.from_string(response.text)

    def withdraw(self, login: str, session: int, balance: float) -> OperationResponse:
        return self._post(
            "/account/withdraw", {"login": login, "session": session, "amount": balance}
        )

    def deposit(self, login: str, session: int, balance: float) -> OperationResponse:
        return self._post(
            "/account/deposit", {"login": login, "session": session, "amount": balance}
        )

    def get_balance(self, login: str, session: int) -> OperationResponse:
        return self._post("/account/balance", {"login": login, "session": session})

    def register(self, login: str, password: str) -> OperationResponse:
        return self._post("/register", {"login": login, "password": password})

    def login(self, login: str, password: str) -> OperationResponse:
        return self._post("/login", {"login": login, "password": password})

    def logout(self, login: str, active_session: int) -> OperationResponse:
        return self._post(
            "/account/logout", {"login": login, "session": active_session}
        )

    @staticmethod
    def _ping_once(host: str) -> bool:
        try:
            return icmp_ping(host, count=1, timeout=3, privileged=False).is_alive
        except (ICMPLibError, OSError):
            return False

    def ping(self, host: str, retry_count: int) -> bool:
        if not re.fullmatch(r"[a-zA-Z0-9:][a-zA-Z0-9.:%-]{0,252}", host):
            return False
        return any(self._ping_once(host) for _ in range(max(1, retry_count)))
