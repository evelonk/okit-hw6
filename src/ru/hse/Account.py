from collections.abc import Callable

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.OperationResponse import OperationResponse


class Account:
    def __init__(self, login: str) -> None:
        self.storage: IAccountDataSource | None = None
        self.login = login
        self.active_session: int | None = None

    def get_login(self) -> str:
        return self.login

    def get_active_session(self) -> int | None:
        return self.active_session

    def withdraw(self, amount: float) -> OperationResponse:
        return self._perform_operation(
            lambda storage, session: storage.withdraw(self.login, session, amount),
            extra_amount_codes=(OperationResponse.NO_MONEY,),
            accepts_incorrect_session=True,
        )

    def deposit(self, amount: float) -> OperationResponse:
        return self._perform_operation(
            lambda storage, session: storage.deposit(self.login, session, amount)
        )

    def get_balance(self) -> OperationResponse:
        return self._perform_operation(
            lambda storage, session: storage.get_balance(self.login, session),
            accepts_incorrect_session=True,
        )

    def _perform_operation(
        self,
        operation: Callable[[IAccountDataSource, int], OperationResponse],
        *,
        extra_amount_codes: tuple[int, ...] = (),
        accepts_incorrect_session: bool = False,
    ) -> OperationResponse:
        if self.storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE

        response = operation(self.storage, self.active_session)
        return self._normalize_response(
            response, extra_amount_codes, accepts_incorrect_session
        )

    @staticmethod
    def _normalize_response(
        response: OperationResponse,
        extra_amount_codes: tuple[int, ...],
        accepts_incorrect_session: bool,
    ) -> OperationResponse:
        standard_errors = {
            OperationResponse.CONNECTION_ERROR: (
                OperationResponse.CONNECTION_ERROR_RESPONSE
            ),
            OperationResponse.NOT_LOGGED: OperationResponse.NOT_LOGGED_RESPONSE,
        }
        if accepts_incorrect_session:
            standard_errors[OperationResponse.INCORRECT_SESSION] = (
                OperationResponse.INCORRECT_SESSION_RESPONSE
            )
        if response.code in standard_errors:
            return standard_errors[response.code]
        if response.code == OperationResponse.UNDEFINED_ERROR:
            return response
        amount_codes = (OperationResponse.SUCCEED, *extra_amount_codes)
        if response.code in amount_codes and isinstance(response.body, float):
            return OperationResponse(response.code, response.body)
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)

    def init_data_storage(self, accounts_data: IAccountDataSource) -> None:
        self.storage = accounts_data
