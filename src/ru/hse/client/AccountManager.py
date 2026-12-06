from collections import deque
from collections.abc import Callable
from threading import Lock

from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse


class AccountManager:
    _COMMON_ERRORS = (
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    )
    _LOGIN_ERRORS = (
        *_COMMON_ERRORS,
        OperationResponse.NO_USER_INCORRECT_PASSWORD,
        OperationResponse.ALREADY_LOGGED,
    )
    _REGISTER_ERRORS = (*_COMMON_ERRORS, OperationResponse.ALREADY_INITIATED)
    _LOGOUT_ERRORS = (
        *_COMMON_ERRORS,
        OperationResponse.NOT_LOGGED,
        OperationResponse.INCORRECT_SESSION,
    )

    def __init__(
        self,
        serv: IAuthorizationSource | None,
        server_accounts_data: IAccountDataSource | None,
    ) -> None:
        self.server_auth_data: IAuthorizationSource
        self.server_accounts_data: IAccountDataSource
        self.exceptions_list: deque[OperationException] = deque()
        self.accounts_lock = Lock()
        self.exceptions_lock = Lock()
        self.active_accounts: dict[str, Account] = {}
        self.init(serv, server_accounts_data)

    @staticmethod
    def get_encoded_password(password: str | None = None) -> str | None:
        return f"encoded_{password}" if password else None

    def init(
        self,
        auth_source: IAuthorizationSource | None,
        data_source: IAccountDataSource | None,
    ) -> None:
        if hasattr(self, "server_auth_data"):
            raise OperationException(
                OperationResponse(OperationResponse.ALREADY_INITIATED)
            )
        if auth_source is None or data_source is None:
            raise OperationException(OperationResponse(OperationResponse.NULL_ARGUMENT))
        self.server_auth_data = auth_source
        self.server_accounts_data = data_source

    def register(self, login: str, password: str) -> Account | None:
        return self._open_account(login, password, registering=True)

    def login(self, login: str, password: str) -> Account | None:
        return self._open_account(login, password, registering=False)

    def _open_account(
        self, login: str, password: str, *, registering: bool
    ) -> Account | None:
        encoded = self.get_encoded_password(password)
        if not login or encoded is None:
            self._record(OperationResponse(OperationResponse.NULL_ARGUMENT))
            return None

        with self.accounts_lock:
            active = self.active_accounts.get(login)
            if active is not None:
                self._record(self._active_account_error(active, registering))
                return None

            operation = self.call_register if registering else self.call_login
            response = operation(login, encoded)
            if response.code == OperationResponse.SUCCEED and isinstance(
                response.body, Account
            ):
                self.active_accounts[login] = response.body
                return response.body

        self._record(self._open_error(response, registering))
        return None

    @staticmethod
    def _open_error(
        response: OperationResponse, registering: bool
    ) -> OperationResponse:
        if registering and response.code == OperationResponse.ALREADY_INITIATED:
            return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)
        return response

    @staticmethod
    def _active_account_error(account: Account, registering: bool) -> OperationResponse:
        if registering:
            return OperationResponse(OperationResponse.ALREADY_INITIATED)
        return OperationResponse(
            OperationResponse.ALREADY_LOGGED, account.active_session
        )

    def call_register(self, login: str, password: str) -> OperationResponse:
        return self._request_session(
            self.server_auth_data.register,
            login,
            password,
            self._REGISTER_ERRORS,
        )

    def call_login(self, login: str, password: str) -> OperationResponse:
        return self._request_session(
            self.server_auth_data.login,
            login,
            password,
            self._LOGIN_ERRORS,
        )

    def _request_session(
        self,
        operation: Callable[[str, str], OperationResponse],
        login: str,
        password: str,
        remote_errors: tuple[int, ...],
    ) -> OperationResponse:
        response = operation(login, password)
        if response.code in remote_errors:
            return response
        session = response.body
        if response.code != OperationResponse.SUCCEED or not isinstance(session, int):
            return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)

        account = Account(login)
        account.active_session = session
        account.init_data_storage(self.server_accounts_data)
        return OperationResponse(OperationResponse.SUCCEED, account)

    def call_logout(self, account: Account) -> OperationResponse:
        session = account.get_active_session()
        if session is None:
            return OperationResponse(OperationResponse.NOT_LOGGED)
        response = self.server_auth_data.logout(account.get_login(), session)
        if response.code in (OperationResponse.SUCCEED, *self._LOGOUT_ERRORS):
            return response
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)

    def logout(self, account: Account | None) -> bool:
        if account is None or not account.get_login():
            self._record(OperationResponse(OperationResponse.NULL_ARGUMENT))
            return False

        login = account.get_login()
        with self.accounts_lock:
            active = self.active_accounts.get(login)
            if active is None:
                self._record(OperationResponse(OperationResponse.NOT_LOGGED))
                return False
            response = self.call_logout(active)
            if response.code == OperationResponse.SUCCEED:
                del self.active_accounts[login]
                return True
            self._record(response)
            return False

    def _record(self, response: OperationResponse) -> None:
        self.register_exception(OperationException(response))

    def register_exception(self, exception: OperationException) -> None:
        with self.exceptions_lock:
            self.exceptions_list.append(exception)

    def get_exceptions(self) -> list[OperationException]:
        with self.exceptions_lock:
            return list(self.exceptions_list)
