# 07-pytest-parse-fixed

~~~~text
F..FFFF......FFFFFFFFFFFFFFFFFFF...FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF    [100%]
=================================== FAILURES ===================================
_____________ TestServerlessAccountManagerAuth.test_login_success ______________

self = <TestServerlessAccountManagerAuth.TestServerlessAccountManagerAuth object at 0x10901a570>

    def test_login_success(self):
        #arrange
        correct_login = "user"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(
            correct_password)  # Предположим, что метод существует в классе или импортирован
        correct_session = 1
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
    
        #arrange_2
        account_manager = AccountManager(self.auth_source, self.data_source)
    
        #act
>       account = account_manager.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessAccountManagerAuth.py:32: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10908c920>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
____ TestServerlessAccountManagerAuth.test_call_login_already_logged_local _____

self = <TestServerlessAccountManagerAuth.TestServerlessAccountManagerAuth object at 0x109206630>

    def test_call_login_already_logged_local(self):
        #arrange
        correct_login = "user"
        incorrect_password = "somePassword"
        encodedIncorrect = "mocked_encoded"
        correct_session = 1
    
        #record
        self.auth_source.login.side_effect = [
            OperationResponse(OperationResponse.SUCCEED, correct_session),
            OperationResponse(OperationResponse.ALREADY_LOGGED, correct_session)]
    
        #arrange_2
        account_manager = AccountManager(self.auth_source, self.data_source)
>       account_manager.login(correct_login, incorrect_password)

tests/ru/hse/client/TestServerlessAccountManagerAuth.py:111: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109b62bd0>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
_____________ TestServerlessAccountManagerAuth.test_logout_success _____________

self = <TestServerlessAccountManagerAuth.TestServerlessAccountManagerAuth object at 0x109206780>

    def test_logout_success(self):
        # arrange
        correct_login = "user"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        correct_session = 1
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
    
        # arrange_2
        account_manager = AccountManager(self.auth_source, self.data_source)
>       account = account_manager.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessAccountManagerAuth.py:142: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109b1c290>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
________ TestServerlessAccountManagerAuth.test_logout_not_logged_remote ________

self = <TestServerlessAccountManagerAuth.TestServerlessAccountManagerAuth object at 0x1092068d0>

    def test_logout_not_logged_remote(self):
        # arrange
        correct_login = "user"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        correct_session = 1
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
    
        # arrange_2
        account_manager = AccountManager(self.auth_source, self.data_source)
>       account = account_manager.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessAccountManagerAuth.py:166: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109c2f2f0>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
________ TestServerlessAccountManagerAuth.test_logout_not_logged_local _________

self = <TestServerlessAccountManagerAuth.TestServerlessAccountManagerAuth object at 0x109206a80>

    def test_logout_not_logged_local(self):
        # arrange
        correct_login = "user"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        correct_session = 1
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
    
        # arrange_2
        account_manager = AccountManager(self.auth_source, self.data_source)
>       account = account_manager.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessAccountManagerAuth.py:194: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109bc2bd0>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
________ TestServerlessAccountManagerAuth.test_logout_incorrect_session ________

self = <TestServerlessAccountManagerAuth.TestServerlessAccountManagerAuth object at 0x109207620>

    def test_logout_incorrect_session(self):
        # arrange
        correct_login = "user"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        correct_session = 1
        incorrect_session = 9
        delta_correct_deposit = 100.0
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, correct_session)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.INCORRECT_SESSION, None)
    
        # arrange_2
        account_manager = AccountManager(self.auth_source, self.data_source)
>       account = account_manager.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessAccountManagerAuth.py:329: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109d2bcb0>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
____________ TestServerlessAccountModuleData.test_deposit_no_source ____________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x109207aa0>

    def test_deposit_no_source(self):
        #arrange
        correct_login = "user"
        correct_session = 1
        delta_correct = 100.0
>       account = Account(correct_login)

tests/ru/hse/client/TestServerlessAccountModuleData.py:20: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109d28d40>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
_____________ TestServerlessAccountModuleData.test_deposit_success _____________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x1091b9df0>

    def test_deposit_success(self):
        #arrange
        correct_login = "user"
        correct_session = 1
        delta_correct = 100.0
    
        #record
        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct)
    
        #arrange_2
>       account = Account(correct_login)

tests/ru/hse/client/TestServerlessAccountModuleData.py:41: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109da6b10>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
__________ TestServerlessAccountModuleData.test_deposit_exceptions[2] __________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x1091b9fa0>
exception_code = 2

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_deposit_exceptions(self, exception_code):
        #arrange
        correct_login = "user"
        correct_session = 1
        delta_correct = 100.0
    
        #record
        self.data_source.deposit.return_value = OperationResponse(exception_code, None)
    
        #arrange_2
>       account = Account(correct_login)

tests/ru/hse/client/TestServerlessAccountModuleData.py:72: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109baeea0>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
_________ TestServerlessAccountModuleData.test_deposit_exceptions[11] __________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x109207b60>
exception_code = 11

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_deposit_exceptions(self, exception_code):
        #arrange
        correct_login = "user"
        correct_session = 1
        delta_correct = 100.0
    
        #record
        self.data_source.deposit.return_value = OperationResponse(exception_code, None)
    
        #arrange_2
>       account = Account(correct_login)

tests/ru/hse/client/TestServerlessAccountModuleData.py:72: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109d59a90>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
__________ TestServerlessAccountModuleData.test_deposit_exceptions[5] __________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x109207410>
exception_code = 5

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_deposit_exceptions(self, exception_code):
        #arrange
        correct_login = "user"
        correct_session = 1
        delta_correct = 100.0
    
        #record
        self.data_source.deposit.return_value = OperationResponse(exception_code, None)
    
        #arrange_2
>       account = Account(correct_login)

tests/ru/hse/client/TestServerlessAccountModuleData.py:72: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109d4d910>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
___________ TestServerlessAccountModuleData.test_withdraw_no_source ____________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x109206ea0>

    def test_withdraw_no_source(self):
        #arrange
        correct_login = "user"
        correct_session = 1
        delta_withdraw = 100.0
>       account = Account(correct_login)

tests/ru/hse/client/TestServerlessAccountModuleData.py:90: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109d732c0>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
____________ TestServerlessAccountModuleData.test_withdraw_no_money ____________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x1092067b0>

    def test_withdraw_no_money(self):
        #arrange
        correct_login = "user"
        correct_session = 1
        init_balance = 50.0
        delta_too_much_withdraw = 100.0
    
        #record
        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NO_MONEY, init_balance)
    
        #arrange_2
>       account = Account(correct_login)

tests/ru/hse/client/TestServerlessAccountModuleData.py:112: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109d3fef0>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
____________ TestServerlessAccountModuleData.test_withdraw_success _____________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x1091b9d90>

    def test_withdraw_success(self):
        #arrange
        correct_login = "user"
        correct_session = 1
        init_balance = 100.0
        delta_correct_deposit = 100.0
        delta_correct_withdraw = 100.0
    
        #record
        deposit_response = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
        withdraw_response = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit - delta_correct_withdraw)
        self.data_source.deposit.return_value = deposit_response
        self.data_source.withdraw.return_value = withdraw_response
    
        #arrange_2
>       account = Account(correct_login)

tests/ru/hse/client/TestServerlessAccountModuleData.py:140: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109d7a1b0>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
_________ TestServerlessAccountModuleData.test_withdraw_exceptions[2] __________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x1091ba300>
exception_code = 2

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_withdraw_exceptions(self, exception_code):
        #arrange
        correct_login = "user"
        correct_session = 1
        init_balance = 50.0
        delta_correct_withdraw = 100.0
    
        #record
        self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
    
        #arrange_2
>       account = Account(correct_login)

tests/ru/hse/client/TestServerlessAccountModuleData.py:172: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109e071d0>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
_________ TestServerlessAccountModuleData.test_withdraw_exceptions[11] _________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x1091ba4e0>
exception_code = 11

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_withdraw_exceptions(self, exception_code):
        #arrange
        correct_login = "user"
        correct_session = 1
        init_balance = 50.0
        delta_correct_withdraw = 100.0
    
        #record
        self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
    
        #arrange_2
>       account = Account(correct_login)

tests/ru/hse/client/TestServerlessAccountModuleData.py:172: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109e0e060>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
_________ TestServerlessAccountModuleData.test_withdraw_exceptions[5] __________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x1091ba5a0>
exception_code = 5

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_withdraw_exceptions(self, exception_code):
        #arrange
        correct_login = "user"
        correct_session = 1
        init_balance = 50.0
        delta_correct_withdraw = 100.0
    
        #record
        self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
    
        #arrange_2
>       account = Account(correct_login)

tests/ru/hse/client/TestServerlessAccountModuleData.py:172: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x1091ba0f0>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
__________ TestServerlessAccountModuleData.test_get_balance_no_source __________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x1091ba720>

    def test_get_balance_no_source(self):
        #arrange
        correct_login = "user"
        correct_session = 1
>       account = Account(correct_login)

tests/ru/hse/client/TestServerlessAccountModuleData.py:194: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109dfff50>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
___________ TestServerlessAccountModuleData.test_get_balance_success ___________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x1091ba8d0>

    def test_get_balance_success(self):
        #arrange
        correct_login = "user"
        correct_session = 1
        init_balance = 50.0
    
        #record
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, init_balance)
    
        #arrange_2
>       account = Account(correct_login)

tests/ru/hse/client/TestServerlessAccountModuleData.py:221: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109dc0080>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
________ TestServerlessAccountModuleData.test_get_balance_exceptions[2] ________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x1091baae0>
exception_code = 2

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_get_balance_exceptions(self, exception_code):
        #arrange
        correct_login = "user"
        correct_session = 1
        init_balance = 50.0
    
        #record
        error_response = OperationResponse(exception_code, None)
        self.data_source.get_balance.return_value = error_response
    
        #arrange_2
>       account = Account(correct_login)

tests/ru/hse/client/TestServerlessAccountModuleData.py:252: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109e5db50>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
_______ TestServerlessAccountModuleData.test_get_balance_exceptions[11] ________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x1091bacc0>
exception_code = 11

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_get_balance_exceptions(self, exception_code):
        #arrange
        correct_login = "user"
        correct_session = 1
        init_balance = 50.0
    
        #record
        error_response = OperationResponse(exception_code, None)
        self.data_source.get_balance.return_value = error_response
    
        #arrange_2
>       account = Account(correct_login)

tests/ru/hse/client/TestServerlessAccountModuleData.py:252: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109dffe90>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
________ TestServerlessAccountModuleData.test_get_balance_exceptions[5] ________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x1091bad80>
exception_code = 5

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_get_balance_exceptions(self, exception_code):
        #arrange
        correct_login = "user"
        correct_session = 1
        init_balance = 50.0
    
        #record
        error_response = OperationResponse(exception_code, None)
        self.data_source.get_balance.return_value = error_response
    
        #arrange_2
>       account = Account(correct_login)

tests/ru/hse/client/TestServerlessAccountModuleData.py:252: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109e76480>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
____________ TestServerlessAccountModuleData.test_account_get_login ____________

self = <TestServerlessAccountModuleData.TestServerlessAccountModuleData object at 0x1091baf00>

    def test_account_get_login(self):
        #arrange
        correct_login = "user"
    
        #act
>       account = Account(correct_login)

tests/ru/hse/client/TestServerlessAccountModuleData.py:269: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109e95d30>, login = 'user'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
____ TestServerlessClientIntegrationAuth.test_client_login_correct_success _____

self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x1094f2d80>

    def test_client_login_correct_success(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
    
        #act
>       account = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:33: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109e57470>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
_ TestServerlessClientIntegrationAuth.test_client_logout_login_correct_success _

self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x1094edb80>

    def test_client_logout_login_correct_success(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
    
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:79: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109f6db50>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
__ TestServerlessClientIntegrationAuth.test_client_login_login_already_logged __

self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x1094ede20>

    def test_client_login_login_already_logged(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
    
        #record
        self.auth_source.login.side_effect = [
            OperationResponse(OperationResponse.SUCCEED, session_id),
            OperationResponse(OperationResponse.ALREADY_LOGGED, None)
        ]
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:103: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109f75670>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
___ TestServerlessClientIntegrationAuth.test_client_logout_not_logged_remote ___

self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x1094ee0c0>

    def test_client_logout_not_logged_remote(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:127: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109f9a6c0>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
___ TestServerlessClientIntegrationAuth.test_client_logout_not_logged_local ____

self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x1094ee780>

    def test_client_logout_not_logged_local(self):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        client = Client(self.auth_source, self.data_source)
>       a = Account(correct_login)  # white box :(

tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:147: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109f979b0>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
____ TestServerlessClientIntegrationAuth.test_client_logout_logged_success _____

self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x1094eeb40>

    def test_client_logout_logged_success(self):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:174: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x109fe2f30>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
____ TestServerlessClientIntegrationAuth.test_client_logout_exceptions[11] _____

self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x1094eee10>
exception_code = 11

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_client_logout_exceptions(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.auth_source.logout.return_value = OperationResponse(exception_code, None)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:199: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a092b40>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
_____ TestServerlessClientIntegrationAuth.test_client_logout_exceptions[5] _____

self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x1094eeed0>
exception_code = 5

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_client_logout_exceptions(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.auth_source.logout.return_value = OperationResponse(exception_code, None)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:199: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a075dc0>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
_ TestServerlessClientIntegrationAuth.test_client_double_logout_logged_success _

self = <TestServerlessClientIntegrationAuth.TestServerlessClientIntegrationAuth object at 0x109524710>

    def test_client_double_logout_logged_success(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)  # Предположим, что метод get_encoded_password имитирован или существует в классе (используется как есть)
        session_id = 1
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.auth_source.logout.side_effect = [
            OperationResponse(OperationResponse.SUCCEED, None),
            OperationResponse(OperationResponse.NOT_LOGGED, None)
        ]
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       account = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:226: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a0c5880>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_get_balance_correct_success __

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x1094ee8a0>

    def test_client_get_balance_correct_success(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
    
        #record (имитируем поведение)
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:32: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a0e9a30>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_get_balance_local_not_logged_exceptions _

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x1094edac0>

    def test_client_get_balance_local_not_logged_exceptions(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.NOT_LOGGED, start_balance)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:55: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a194980>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
__ TestServerlessClientIntegrationData.test_client_get_balance_exceptions[2] ___

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109524fe0>
exception_code = 2

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_client_get_balance_exceptions(self, exception_code):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.get_balance.return_value = OperationResponse(exception_code, start_balance)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:88: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a1705c0>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
__ TestServerlessClientIntegrationData.test_client_get_balance_exceptions[11] __

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x1095251c0>
exception_code = 11

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_client_get_balance_exceptions(self, exception_code):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.get_balance.return_value = OperationResponse(exception_code, start_balance)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:88: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a11a930>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
__ TestServerlessClientIntegrationData.test_client_get_balance_exceptions[5] ___

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x1095252b0>
exception_code = 5

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_client_get_balance_exceptions(self, exception_code):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.get_balance.return_value = OperationResponse(exception_code, start_balance)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:88: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a0e73b0>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
___ TestServerlessClientIntegrationData.test_client_deposit_correct_success ____

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109525460>

    def test_client_deposit_correct_success(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        delta_correct_deposit = 100.0
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:117: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a28d6a0>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_deposit_correct_get_balance_test_success _

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109525700>

    def test_client_deposit_correct_get_balance_test_success(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        delta_correct_deposit = 100.0
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, delta_correct_deposit)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:140: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a1de0c0>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_deposit_local_not_logged_exception _

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x1095258e0>

    def test_client_deposit_local_not_logged_exception(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_correct_deposit = 100.0
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
        self.data_source.deposit.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:165: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a203530>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_deposit_not_logged_exception_get_balance _

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109525a90>

    def test_client_deposit_not_logged_exception_get_balance(self):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_correct_deposit = 100.0
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
        self.data_source.deposit.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:198: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a24b140>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
____ TestServerlessClientIntegrationData.test_client_deposit_exceptions[2] _____

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109525d00>
exception_code = 2

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_client_deposit_exceptions(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        delta_correct_deposit = 100.0
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.deposit.return_value = OperationResponse(exception_code, None)
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:233: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a1bb740>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
____ TestServerlessClientIntegrationData.test_client_deposit_exceptions[11] ____

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109525f40>
exception_code = 11

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_client_deposit_exceptions(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        delta_correct_deposit = 100.0
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.deposit.return_value = OperationResponse(exception_code, None)
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:233: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a354200>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
____ TestServerlessClientIntegrationData.test_client_deposit_exceptions[5] _____

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109526000>
exception_code = 5

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_client_deposit_exceptions(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        delta_correct_deposit = 100.0
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.deposit.return_value = OperationResponse(exception_code, None)
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:233: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a396570>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_deposit_exceptions_get_balance[2] _

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x1095262d0>
exception_code = 2

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_client_deposit_exceptions_get_balance(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_correct_deposit = 100.0
    
        # record
        self.auth_source.login.side_effect = [
            OperationResponse(OperationResponse.SUCCEED, session_id),
            OperationResponse(OperationResponse.SUCCEED, session_id)
        ]
        self.data_source.deposit.return_value = OperationResponse(exception_code, None)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:269: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a33f0e0>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_deposit_exceptions_get_balance[11] _

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x10950e930>
exception_code = 11

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_client_deposit_exceptions_get_balance(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_correct_deposit = 100.0
    
        # record
        self.auth_source.login.side_effect = [
            OperationResponse(OperationResponse.SUCCEED, session_id),
            OperationResponse(OperationResponse.SUCCEED, session_id)
        ]
        self.data_source.deposit.return_value = OperationResponse(exception_code, None)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:269: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a2d86b0>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_deposit_exceptions_get_balance[5] _

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x10950f3b0>
exception_code = 5

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_client_deposit_exceptions_get_balance(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_correct_deposit = 100.0
    
        # record
        self.auth_source.login.side_effect = [
            OperationResponse(OperationResponse.SUCCEED, session_id),
            OperationResponse(OperationResponse.SUCCEED, session_id)
        ]
        self.data_source.deposit.return_value = OperationResponse(exception_code, None)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:269: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a3351f0>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
__________ TestServerlessClientIntegrationData.test_withdraw_no_money __________

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x10950d5b0>

    def test_withdraw_no_money(self):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        session_id = 1
        more_balance_withdraw = 100.0
        initial_balance = 50.0
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NO_MONEY,
                                                                     initial_balance)  # Предполагаем метод "withdrawal" вместо "withdraw"
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       account = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:298: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a2d56d0>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
_________ TestServerlessClientIntegrationData.test_withdraw_successful _________

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x10950d7c0>

    def test_withdraw_successful(self):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        session_id = 1
        deposit_amount = 500.0
        withdraw_amount = 200.0
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, deposit_amount)
        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.SUCCEED,
                                                                   deposit_amount - withdraw_amount)
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       account = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:326: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a3ce0f0>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
__ TestServerlessClientIntegrationData.test_withdraw_correct_balance_success ___

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x10950d970>

    def test_withdraw_correct_balance_success(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(
            correct_password)  # Замените на актуальную реализацию получения хеша пароля
        session_id = 1
        start_balance = 0.0
        delta_withdraw = 100.0
        delta_deposit = 100.0
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.deposit.return_value = OperationResponse(OperationResponse.SUCCEED, delta_deposit)
        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.SUCCEED,
                                                                   delta_deposit - delta_withdraw)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED,
                                                                     delta_deposit - delta_withdraw)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       account = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:356: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a49b560>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
____ TestServerlessClientIntegrationData.test_withdraw_not_logged_exception ____

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x10950dbe0>

    def test_withdraw_not_logged_exception(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        delta_withdraw = 100.0
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       account = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:382: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a423fe0>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
___ TestServerlessClientIntegrationData.test_withdraw_not_logged_get_balance ___

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x10950de80>

    def test_withdraw_not_logged_get_balance(self):
        #arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_withdraw = 100.0
    
        #record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, None)
        self.data_source.withdraw.return_value = OperationResponse(OperationResponse.NOT_LOGGED, None)
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
    
        #arrange_2
        client = Client(self.auth_source, self.data_source)
>       account = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:414: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a44f740>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
____ TestServerlessClientIntegrationData.test_client_withdraw_exceptions[2] ____

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x10950e210>
exception_code = 2

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_client_withdraw_exceptions(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_correct_withdraw = 100.0
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:448: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a40b320>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
___ TestServerlessClientIntegrationData.test_client_withdraw_exceptions[11] ____

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x10950e540>
exception_code = 11

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_client_withdraw_exceptions(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_correct_withdraw = 100.0
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:448: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a470800>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
____ TestServerlessClientIntegrationData.test_client_withdraw_exceptions[5] ____

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x10950e600>
exception_code = 5

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR,
    ])
    def test_client_withdraw_exceptions(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_correct_withdraw = 100.0
    
        # record
        self.auth_source.login.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
    
        # arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:448: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a4c9280>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_withdraw_exceptions_get_balance[2] _

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x1094edca0>
exception_code = 2

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_client_withdraw_exceptions_get_balance(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_correct_withdraw = 100.0
    
        # record
        self.auth_source.login.side_effect = [
            OperationResponse(OperationResponse.SUCCEED, session_id),
            OperationResponse(OperationResponse.SUCCEED, session_id)
        ]
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
    
        # Arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:487: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a58d130>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_withdraw_exceptions_get_balance[11] _

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109525ca0>
exception_code = 11

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_client_withdraw_exceptions_get_balance(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_correct_withdraw = 100.0
    
        # record
        self.auth_source.login.side_effect = [
            OperationResponse(OperationResponse.SUCCEED, session_id),
            OperationResponse(OperationResponse.SUCCEED, session_id)
        ]
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
    
        # Arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:487: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a5b1c70>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
_ TestServerlessClientIntegrationData.test_client_withdraw_exceptions_get_balance[5] _

self = <TestServerlessClientIntegrationData.TestServerlessClientIntegrationData object at 0x109525a30>
exception_code = 5

    @pytest.mark.parametrize("exception_code", [
        OperationResponse.NOT_LOGGED,
        OperationResponse.CONNECTION_ERROR,
        OperationResponse.UNDEFINED_ERROR
    ])
    def test_client_withdraw_exceptions_get_balance(self, exception_code):
        # arrange
        correct_login = "someLogin"
        correct_password = "somePassword"
        encoded_password = AccountManager.get_encoded_password(correct_password)
        session_id = 1
        start_balance = 0.0
        delta_correct_withdraw = 100.0
    
        # record
        self.auth_source.login.side_effect = [
            OperationResponse(OperationResponse.SUCCEED, session_id),
            OperationResponse(OperationResponse.SUCCEED, session_id)
        ]
        self.auth_source.logout.return_value = OperationResponse(OperationResponse.SUCCEED, session_id)
        self.data_source.withdraw.return_value = OperationResponse(exception_code, None)
        self.data_source.get_balance.return_value = OperationResponse(OperationResponse.SUCCEED, start_balance)
    
        # Arrange_2
        client = Client(self.auth_source, self.data_source)
>       a = client.login(correct_login, correct_password)

tests/ru/hse/client/TestServerlessClientIntegrationData.py:487: 
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 
src/ru/hse/client/Client.py:38: in login
    account = self.account_manager.login(login, password)
src/ru/hse/client/AccountManager.py:80: in login
    response = self.call_login(login, hashed)
src/ru/hse/client/AccountManager.py:123: in call_login
    account = Account(login)
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ 

self = <ru.hse.Account.Account object at 0x10a52a300>, login = 'someLogin'

    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self._private_key = [None] * 256
        self.active_session = None
    
>       r = random.Random(hash(login))
E       NameError: name 'random' is not defined. Did you forget to import 'random'

src/ru/hse/Account.py:15: NameError
=========================== short test summary info ============================
FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_login_success
FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_call_login_already_logged_local
FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_success
FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_not_logged_remote
FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_not_logged_local
FAILED tests/ru/hse/client/TestServerlessAccountManagerAuth.py::TestServerlessAccountManagerAuth::test_logout_incorrect_session
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_no_source
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_success
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[2]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[11]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_deposit_exceptions[5]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_no_source
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_no_money
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_success
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[2]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[11]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_withdraw_exceptions[5]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_no_source
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_success
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[2]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[11]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_get_balance_exceptions[5]
FAILED tests/ru/hse/client/TestServerlessAccountModuleData.py::TestServerlessAccountModuleData::test_account_get_login
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_correct_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_login_correct_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_login_login_already_logged
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_not_logged_remote
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_not_logged_local
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_logged_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_exceptions[11]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_logout_exceptions[5]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationAuth.py::TestServerlessClientIntegrationAuth::test_client_double_logout_logged_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_correct_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_local_not_logged_exceptions
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[2]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[11]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_get_balance_exceptions[5]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_correct_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_correct_get_balance_test_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_local_not_logged_exception
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_not_logged_exception_get_balance
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[2]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[11]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions[5]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[2]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[11]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_deposit_exceptions_get_balance[5]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_no_money
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_successful
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_correct_balance_success
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_not_logged_exception
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_withdraw_not_logged_get_balance
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[2]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[11]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions[5]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[2]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[11]
FAILED tests/ru/hse/client/TestServerlessClientIntegrationData.py::TestServerlessClientIntegrationData::test_client_withdraw_exceptions_get_balance[5]
58 failed, 11 passed in 3.19s

~~~~
