# bandit -r tests

Код возврата: 1

~~~~text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.14
Run started:2026-12-06 09:48:15.150404+00:00

Test results:
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestOperationResponse.py:10:4
9	    decoded = OperationResponse.from_string(encoded)
10	    assert decoded.code == OperationResponse.SUCCEED
11	    assert type(decoded.body) is type(value)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestOperationResponse.py:11:4
10	    assert decoded.code == OperationResponse.SUCCEED
11	    assert type(decoded.body) is type(value)
12	    assert decoded.body == value

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestOperationResponse.py:12:4
11	    assert type(decoded.body) is type(value)
12	    assert decoded.body == value
13	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestOperationResponse.py:17:4
16	    response = OperationResponse.from_string("4|3|5|1|detail|message")
17	    assert response.code == OperationResponse.INCORRECT_RESPONSE
18	    assert str(response.body) == "UNDEFINED ERROR[detail|message]"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestOperationResponse.py:18:4
17	    assert response.code == OperationResponse.INCORRECT_RESPONSE
18	    assert str(response.body) == "UNDEFINED ERROR[detail|message]"
19	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestOperationResponse.py:24:4
23	    response = OperationResponse.from_string(value)
24	    assert response.code == OperationResponse.UNDEFINED_ERROR
25	    assert response.body == value

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestOperationResponse.py:25:4
24	    assert response.code == OperationResponse.UNDEFINED_ERROR
25	    assert response.body == value

--------------------------------------------------
>> Issue: [B404:blacklist] Consider possible security implications associated with the subprocess module.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/blacklists/blacklist_imports.html#b404-import-subprocess
   Location: tests/ru/hse/client/TestServerClientSystem.py:6:0
5	from pathlib import Path
6	from subprocess import PIPE, Popen, TimeoutExpired
7	from uuid import uuid4

--------------------------------------------------
>> Issue: [B603:subprocess_without_shell_equals_true] subprocess call - check for execution of untrusted input.
   Severity: Low   Confidence: High
   CWE: CWE-78 (https://cwe.mitre.org/data/definitions/78.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b603_subprocess_without_shell_equals_true.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:43:36
42	
43	    with log_path.open("w") as log, Popen(
44	        [java, "-jar", str(jar_path), str(port)],
45	        cwd=run_dir,
46	        stdin=PIPE,
47	        stdout=log,
48	        stderr=log,
49	        text=True,
50	    ) as process:
51	        try:

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:76:8
75	        account = client.register(f"register_{uuid4().hex}", "somePassword")
76	        assert account is not None
77	        assert account.active_session is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:77:8
76	        assert account is not None
77	        assert account.active_session is not None
78	        assert client.logout(account)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:78:8
77	        assert account.active_session is not None
78	        assert client.logout(account)
79	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:84:8
83	        account = client.register(login, "somePassword")
84	        assert account is not None
85	        assert client.logout(account)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:85:8
84	        assert account is not None
85	        assert client.logout(account)
86	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:88:8
87	        account = client.login(login, "somePassword")
88	        assert account is not None
89	        assert account.active_session is not None

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:89:8
88	        assert account is not None
89	        assert account.active_session is not None
90	        assert client.logout(account)

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:90:8
89	        assert account.active_session is not None
90	        assert client.logout(account)
91	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:95:8
94	        account = client.register(f"balance_{uuid4().hex}", "somePassword")
95	        assert account is not None
96	        try:

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:97:12
96	        try:
97	            assert client.get_balance(account) == 0.0
98	            assert client.deposit(account, 25.5) == 25.5

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:98:12
97	            assert client.get_balance(account) == 0.0
98	            assert client.deposit(account, 25.5) == 25.5
99	            assert client.withdraw(account, 10.25) == 15.25

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:99:12
98	            assert client.deposit(account, 25.5) == 25.5
99	            assert client.withdraw(account, 10.25) == 15.25
100	            assert client.get_balance(account) == 15.25

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerClientSystem.py:100:12
99	            assert client.withdraw(account, 10.25) == 15.25
100	            assert client.get_balance(account) == 15.25
101	        finally:

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:19:27
18	        correct_login = "user"
19	        correct_password = "somePassword"
20	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:30:8
29	
30	        assert account is not None, "Account is null after succeed login"
31	        assert account.active_session == correct_session, "Account session is incorrect"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:31:8
30	        assert account is not None, "Account is null after succeed login"
31	        assert account.active_session == correct_session, "Account session is incorrect"
32	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:32:8
31	        assert account.active_session == correct_session, "Account session is incorrect"
32	        assert (
33	            len(account_manager.get_exceptions()) == 0
34	        ), "Exceptions should be empty after successful login"
35	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'wrongPassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:38:29
37	        correct_login = "user"
38	        incorrect_password = "wrongPassword"
39	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:54:8
53	
54	        assert (
55	            account is None
56	        ), "Account is not null after login with invalid credentials"
57	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:57:8
56	        ), "Account is not null after login with invalid credentials"
57	        assert (
58	            len(exceptions) == 1
59	        ), "AccountManager contains 0 or >1 exceptions after incorrect credentials login"
60	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:63:12
62	            response = exc.response
63	            assert (
64	                response.code == OperationResponse.NO_USER_INCORRECT_PASSWORD
65	            ), "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
66	            assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:66:12
65	            ), "Response code is not INCORRECT CREDENTIALS after incorrect credentials call for login"
66	            assert (
67	                response.body is None
68	            ), "Response body is not null after incorrect credentials call of login"
69	        else:

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:76:29
75	        correct_login = "user"
76	        incorrect_password = "somePassword"
77	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:89:8
88	
89	        assert (
90	            account is None
91	        ), "Account не должен быть создан при уже существующей авторизации"
92	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:92:8
91	        ), "Account не должен быть создан при уже существующей авторизации"
92	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
93	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:93:8
92	        assert len(exceptions) == 1, "Количество ошибок должно быть ровно 1"
93	        assert isinstance(
94	            exc, OperationException
95	        ), "Исключение должно быть типа OperationException"
96	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:96:8
95	        ), "Исключение должно быть типа OperationException"
96	        assert (
97	            exc.response.body == correct_session
98	        ), f"Session_id в ответе отличается от {correct_session}"
99	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:99:8
98	        ), f"Session_id в ответе отличается от {correct_session}"
99	        assert (
100	            exc.response.code == OperationResponse.ALREADY_LOGGED
101	        ), "Неверный код ошибки ALREADY_LOGGED"
102	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:105:29
104	        correct_login = "user"
105	        incorrect_password = "somePassword"
106	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:120:8
119	
120	        assert (
121	            account is None
122	        ), "Account is not null after already logged state from local cache for login"
123	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:123:8
122	        ), "Account is not null after already logged state from local cache for login"
123	        assert (
124	            len(exceptions) == 1
125	        ), "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
126	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:126:8
125	        ), "AccountManager contains 0 or >1 errors after already logged state from local cache for login"
126	        assert isinstance(
127	            exc, OperationException
128	        ), "Response is null after already logged state from local cache for login"
129	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:129:8
128	        ), "Response is null after already logged state from local cache for login"
129	        assert (
130	            exc.response.body == correct_session
131	        ), "Response body is equal to already logged session after already logged state from local cache for login"
132	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:132:8
131	        ), "Response body is equal to already logged session after already logged state from local cache for login"
132	        assert (
133	            exc.response.code == OperationResponse.ALREADY_LOGGED
134	        ), "Response code is not ALREADY LOGGED after already logged state from local cache for login"
135	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:138:27
137	        correct_login = "user"
138	        correct_password = "somePassword"
139	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:153:8
152	
153	        assert (
154	            logout_result is True
155	        ), "False returned after succeed call of logout on correct state and credentials"
156	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:156:8
155	        ), "False returned after succeed call of logout on correct state and credentials"
156	        assert (
157	            len(account_manager.get_exceptions()) == 0
158	        ), "Exceptions happens during succeed call of logout on correct state and credentials"
159	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:162:27
161	        correct_login = "user"
162	        correct_password = "somePassword"
163	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:178:8
177	
178	        assert (
179	            logout_result is False
180	        ), "Logout result is true for not_logged code from remote server during logout"
181	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:181:8
180	        ), "Logout result is true for not_logged code from remote server during logout"
181	        assert (
182	            len(account_manager.get_exceptions()) == 1
183	        ), "There are 0 or >1 exceptions for not_logged code from remote server during logout"
184	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:184:8
183	        ), "There are 0 or >1 exceptions for not_logged code from remote server during logout"
184	        assert (
185	            exc.response is not None
186	        ), "Response is null for not_logged code from remote server during logout"
187	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:187:8
186	        ), "Response is null for not_logged code from remote server during logout"
187	        assert (
188	            exc.response.body is None
189	        ), "Response body is null for NOT LOGGED not_logged code from remote server during logout"
190	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:190:8
189	        ), "Response body is null for NOT LOGGED not_logged code from remote server during logout"
190	        assert (
191	            exc.response.code == OperationResponse.NOT_LOGGED
192	        ), "Response code is not NOT LOGGED not_logged code from remote server during logout"
193	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:196:27
195	        correct_login = "user"
196	        correct_password = "somePassword"
197	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:213:8
212	
213	        assert (
214	            logout_result is False
215	        ), "Logout result is true for logout call with no account in cache"
216	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:216:8
215	        ), "Logout result is true for logout call with no account in cache"
216	        assert (
217	            len(account_manager.get_exceptions()) == 1
218	        ), "There are 0 or >1 exceptions for logout call with no account in cache"
219	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:219:8
218	        ), "There are 0 or >1 exceptions for logout call with no account in cache"
219	        assert (
220	            exc.response is not None
221	        ), "Response is null for logout call with no account in cache"
222	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:222:8
221	        ), "Response is null for logout call with no account in cache"
222	        assert (
223	            exc.response.body is None
224	        ), "Response body is not null for logout call with no account in cache"
225	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:225:8
224	        ), "Response body is not null for logout call with no account in cache"
225	        assert (
226	            exc.response.code == OperationResponse.NOT_LOGGED
227	        ), "Response code is not NOT LOGGED for logout call with no account in cache"
228	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:236:8
235	        exc = excinfo.value
236	        assert (
237	            exc is not None
238	        ), "Exception is null after account manager init with first null argument"
239	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:239:8
238	        ), "Exception is null after account manager init with first null argument"
239	        assert (
240	            exc.response is not None
241	        ), "Exception response is null after account manager init with first null argument"
242	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:242:8
241	        ), "Exception response is null after account manager init with first null argument"
242	        assert (
243	            exc.response.code == OperationResponse.NULL_ARGUMENT
244	        ), "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
245	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:245:8
244	        ), "Exception response code is not NULL ARGUMENT after account manager init with first null argument"
245	        assert (
246	            exc.response.body is None
247	        ), "Exception response body is not null after account manager init with first null argument"
248	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:254:8
253	        exc = excinfo.value
254	        assert (
255	            exc is not None
256	        ), "Exception is null after account manager init with second null argument"
257	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:257:8
256	        ), "Exception is null after account manager init with second null argument"
257	        assert (
258	            exc.response is not None
259	        ), "Exception response is null after account manager init with second null argument"
260	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:260:8
259	        ), "Exception response is null after account manager init with second null argument"
260	        assert (
261	            exc.response.code == OperationResponse.NULL_ARGUMENT
262	        ), "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
263	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:263:8
262	        ), "Exception response code is not NULL ARGUMENT after account manager init with second null argument"
263	        assert (
264	            exc.response.body is None
265	        ), "Exception response body is not null after account manager init with second null argument"
266	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:272:8
271	        exc = excinfo.value
272	        assert (
273	            exc is not None
274	        ), "Exception is null after account manager init with both null arguments"
275	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:275:8
274	        ), "Exception is null after account manager init with both null arguments"
275	        assert (
276	            exc.response is not None
277	        ), "Exception response is null after account manager init with both null arguments"
278	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:278:8
277	        ), "Exception response is null after account manager init with both null arguments"
278	        assert (
279	            exc.response.code == OperationResponse.NULL_ARGUMENT
280	        ), "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
281	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:281:8
280	        ), "Exception response code is not NULL ARGUMENT after account manager init with both null arguments"
281	        assert (
282	            exc.response.body is None
283	        ), "Exception response body is not null after account manager init with both null arguments"
284	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:292:8
291	
292	        assert (
293	            account is None
294	        ), "Account is not null after login call with first null argument"
295	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:295:8
294	        ), "Account is not null after login call with first null argument"
295	        assert (
296	            len(exceptions) == 1
297	        ), "There are 0 or >1 exceptions after login call with first null argument"
298	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:298:8
297	        ), "There are 0 or >1 exceptions after login call with first null argument"
298	        assert (
299	            exc.response is not None
300	        ), "Exception response is null after login call with first null argument"
301	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:301:8
300	        ), "Exception response is null after login call with first null argument"
301	        assert (
302	            exc.response.code == OperationResponse.NULL_ARGUMENT
303	        ), "Exception response code is not NULL ARGUMENT after login call with first null argument"
304	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:304:8
303	        ), "Exception response code is not NULL ARGUMENT after login call with first null argument"
304	        assert (
305	            exc.response.body is None
306	        ), "Exception response body is not null after login call with first null argument"
307	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:315:8
314	
315	        assert (
316	            account is None
317	        ), "Account is not null after login call with second null argument"
318	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:318:8
317	        ), "Account is not null after login call with second null argument"
318	        assert (
319	            len(exceptions) == 1
320	        ), "There are 0 or >1 exceptions after login call with second null argument"
321	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:321:8
320	        ), "There are 0 or >1 exceptions after login call with second null argument"
321	        assert (
322	            exc.response is not None
323	        ), "Exception response is null after login call with second null argument"
324	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:324:8
323	        ), "Exception response is null after login call with second null argument"
324	        assert (
325	            exc.response.code == OperationResponse.NULL_ARGUMENT
326	        ), "Exception response code is not NULL ARGUMENT after login call with second null argument"
327	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:327:8
326	        ), "Exception response code is not NULL ARGUMENT after login call with second null argument"
327	        assert (
328	            exc.response.body is None
329	        ), "Exception response body is not null after login call with second null argument"
330	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:338:8
337	
338	        assert (
339	            not logout_result
340	        ), "Logout result is true after logout call with null argument"
341	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:341:8
340	        ), "Logout result is true after logout call with null argument"
341	        assert (
342	            len(exceptions) == 1
343	        ), "There are 0 or >1 exceptions after logout call with null argument"
344	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:344:8
343	        ), "There are 0 or >1 exceptions after logout call with null argument"
344	        assert (
345	            exc.response is not None
346	        ), "Exception response is null after logout call with null argument"
347	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:347:8
346	        ), "Exception response is null after logout call with null argument"
347	        assert (
348	            exc.response.code == OperationResponse.NULL_ARGUMENT
349	        ), "Exception response code is not NULL ARGUMENT after logout call with null argument"
350	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:350:8
349	        ), "Exception response code is not NULL ARGUMENT after logout call with null argument"
350	        assert (
351	            exc.response.body is None
352	        ), "Exception response body is not null after logout call with null argument"
353	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:356:27
355	        correct_login = "user"
356	        correct_password = "somePassword"
357	        correct_session = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:376:8
375	
376	        assert (
377	            not logout_result
378	        ), "logout result is true for logout call with server answer INCORRECT SESSION"
379	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:379:8
378	        ), "logout result is true for logout call with server answer INCORRECT SESSION"
379	        assert (
380	            len(exceptions) == 1
381	        ), "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
382	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:382:8
381	        ), "There are 0 or >1 exceptions for logout call with server answer INCORRECT SESSION"
382	        assert (
383	            exc.response is not None
384	        ), "Exception response is null for logout call with server answer INCORRECT SESSION"
385	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:385:8
384	        ), "Exception response is null for logout call with server answer INCORRECT SESSION"
385	        assert (
386	            exc.response.code == OperationResponse.INCORRECT_SESSION
387	        ), "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
388	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountManagerAuth.py:388:8
387	        ), "Exception response code is not INCORRECT SESSION for logout call with server answer INCORRECT SESSION"
388	        assert (
389	            exc.response.body is None
390	        ), "Exception response body is not null for logout call with server answer INCORRECT SESSION"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:24:8
23	
24	        assert (
25	            response is not None
26	        ), "Deposit function return is null for connection error"
27	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:27:8
26	        ), "Deposit function return is null for connection error"
27	        assert (
28	            response.code == OperationResponse.CONNECTION_ERROR
29	        ), "Error code incorrect during deposit"
30	        assert response.body is None, "Body should be null for connection error"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:30:8
29	        ), "Error code incorrect during deposit"
30	        assert response.body is None, "Body should be null for connection error"
31	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:47:8
46	
47	        assert response is not None, "Response is null for correct deposit"
48	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:48:8
47	        assert response is not None, "Response is null for correct deposit"
48	        assert (
49	            response.code == OperationResponse.SUCCEED
50	        ), "Response code is not succeed for correct deposit"
51	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:51:8
50	        ), "Response code is not succeed for correct deposit"
51	        assert (
52	            response.body is not None
53	        ), "Response data field is null for correct deposit"
54	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:54:8
53	        ), "Response data field is null for correct deposit"
54	        assert isinstance(
55	            response.body, float
56	        ), "Response data field value has incorrect type for correct deposit"
57	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:57:8
56	        ), "Response data field value has incorrect type for correct deposit"
57	        assert math.isclose(
58	            response.body, delta_correct, rel_tol=1e-3
59	        ), "Returned balance after correct deposit is not equal to value added by deposit"
60	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:83:8
82	        code_message = OperationResponse.code_to_error_message(exception_code)
83	        assert (
84	            response is not None
85	        ), f"Response is null on deposit with system code({code_message})"
86	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:86:8
85	        ), f"Response is null on deposit with system code({code_message})"
86	        assert (
87	            response.code == exception_code
88	        ), f"Response return value is not expected system code for incorrect deposit ({code_message})"
89	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:89:8
88	        ), f"Response return value is not expected system code for incorrect deposit ({code_message})"
89	        assert (
90	            response.body is None
91	        ), f"Reponse data field is not null for server code where it needs to be so({code_message})"
92	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:102:8
101	
102	        assert (
103	            response is not None
104	        ), "Response is not null for withdraw on not connected account"
105	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:105:8
104	        ), "Response is not null for withdraw on not connected account"
105	        assert (
106	            response.code == OperationResponse.CONNECTION_ERROR
107	        ), "Response code is not connection error for not connected account and withdraw call"
108	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:108:8
107	        ), "Response code is not connection error for not connected account and withdraw call"
108	        assert (
109	            response.body is None
110	        ), "Response code is not null for withdraw on not connected account"
111	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:128:8
127	
128	        assert response is not None, "Response is null for too-much call on withdraw"
129	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:129:8
128	        assert response is not None, "Response is null for too-much call on withdraw"
129	        assert (
130	            response.code == OperationResponse.NO_MONEY
131	        ), "Response code is not NO_MONEY for too-much withdraw call"
132	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:132:8
131	        ), "Response code is not NO_MONEY for too-much withdraw call"
132	        assert math.isclose(
133	            response.body, init_balance, rel_tol=1e-3
134	        ), "Response data is not a start balance for NO_MONEY on too-much withdraw"
135	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:159:8
158	
159	        assert response is not None, "Response is null for correct withdraw"
160	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:160:8
159	        assert response is not None, "Response is null for correct withdraw"
160	        assert (
161	            response.code == OperationResponse.SUCCEED
162	        ), "Response code is not Succeed for correct withdraw"
163	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:163:8
162	        ), "Response code is not Succeed for correct withdraw"
163	        assert (
164	            response.body is not None
165	        ), "Response data is null when it needs to be not-null for correct withdraw"
166	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:166:8
165	        ), "Response data is null when it needs to be not-null for correct withdraw"
166	        assert isinstance(
167	            response.body, float
168	        ), "Response data type is not Double as expected for correct withdraw"
169	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:169:8
168	        ), "Response data type is not Double as expected for correct withdraw"
169	        assert math.isclose(
170	            response.body, delta_correct_deposit - delta_correct_withdraw, rel_tol=1e-3
171	        ), "Withdraw result is not equal to deposit-withdraw for correct withdraw"
172	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:195:8
194	
195	        assert (
196	            response is not None
197	        ), f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
198	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:198:8
197	        ), f"Response is null for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
198	        assert (
199	            response.code == exception_code
200	        ), f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
201	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:201:8
200	        ), f"Response code is not equal to server code for withdraw with server code ({OperationResponse.code_to_error_message(exception_code)})"
201	        assert (
202	            response.body is None
203	        ), f"Withdraw result body not null for server code {OperationResponse.code_to_error_message(exception_code)}"
204	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:213:8
212	
213	        assert (
214	            response is not None
215	        ), "Response is null for getBalance on not connected account"
216	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:216:8
215	        ), "Response is null for getBalance on not connected account"
216	        assert (
217	            response.code == OperationResponse.CONNECTION_ERROR
218	        ), f"Expected CONNECTION_ERROR but got Connection error in getBalance test"
219	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:219:8
218	        ), f"Expected CONNECTION_ERROR but got Connection error in getBalance test"
219	        assert (
220	            response.body is None
221	        ), "Response data body should be None when no dataSource initialized"
222	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:238:8
237	
238	        assert response is not None, "Response is null for correct getBalance"
239	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:239:8
238	        assert response is not None, "Response is null for correct getBalance"
239	        assert (
240	            response.code == OperationResponse.SUCCEED
241	        ), "Response code is not succeed for correct getBalance"
242	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:242:8
241	        ), "Response code is not succeed for correct getBalance"
242	        assert (
243	            response.body is not None
244	        ), "Response data is null where it needs to be not null for correct getBalance"
245	        assert isinstance(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:245:8
244	        ), "Response data is null where it needs to be not null for correct getBalance"
245	        assert isinstance(
246	            response.body, float
247	        ), "Response data have incorrect type for correct getBalance"
248	        assert math.isclose(

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:248:8
247	        ), "Response data have incorrect type for correct getBalance"
248	        assert math.isclose(
249	            response.body, init_balance, rel_tol=1e-3
250	        ), "Response data is not equal to balance according to correct getBalance"
251	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:274:8
273	
274	        assert (
275	            response is not None
276	        ), f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
277	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:277:8
276	        ), f"Response is null for getBalance with server code {OperationResponse.code_to_error_message(exception_code)}"
277	        assert (
278	            response.code == exception_code
279	        ), f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
280	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:280:8
279	        ), f"Response code is not equal to server code for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
280	        assert (
281	            response.body is None
282	        ), f"Response data is not null for getBalance with server code ({OperationResponse.code_to_error_message(exception_code)})"
283	

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessAccountModuleData.py:289:8
288	
289	        assert (
290	            correct_login == account.get_login()
291	        ), "account login is not equal to passed throw constructor"

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:20:27
19	        correct_login = "someLogin"
20	        correct_password = "somePassword"
21	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:31:8
30	
31	        assert account is not None, "Account is null after succeed login"
32	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:32:8
31	        assert account is not None, "Account is null after succeed login"
32	        assert (
33	            account.active_session == session_id
34	        ), "Active session incorrect after correct login"
35	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:46:27
45	        correct_login = "someLogin"
46	        correct_password = "somePassword"
47	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:58:8
57	
58	        assert (
59	            excinfo.value.response.code == exception_code
60	        ), "Exception code is not relevant to server answer"
61	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:64:27
63	        correct_login = "someLogin"
64	        correct_password = "somePassword"
65	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:83:8
82	
83	        assert (
84	            a is not None
85	        ), "Login - logout - login sequence needs to be succeed but it is not"
86	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:89:27
88	        correct_login = "someLogin"
89	        correct_password = "somePassword"
90	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:108:8
107	        exc = excinfo.value
108	        assert (
109	            exc.response.code == OperationResponse.ALREADY_LOGGED
110	        ), "Logout failed after succeed local login"
111	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:114:27
113	        correct_login = "someLogin"
114	        correct_password = "somePassword"
115	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:132:8
131	
132	        assert (
133	            exc is not None
134	        ), "server returned not logged logout is not resulted by non-empty exeption"
135	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:135:8
134	        ), "server returned not logged logout is not resulted by non-empty exeption"
135	        assert (
136	            exc.response is not None
137	        ), "server returned not logged logout causes null response"
138	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:138:8
137	        ), "server returned not logged logout causes null response"
138	        assert (
139	            exc.response.code == OperationResponse.NOT_LOGGED
140	        ), "server returned not logged logout causes non NOT LOGGER return code"
141	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:144:27
143	        correct_login = "someLogin"
144	        correct_password = "somePassword"
145	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:155:8
154	        exc = exc_info.value
155	        assert (
156	            exc is not None
157	        ), "not logged logout is not resulted by non-empty exeption"
158	        assert exc.response is not None, "not logged logout causes null response"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:158:8
157	        ), "not logged logout is not resulted by non-empty exeption"
158	        assert exc.response is not None, "not logged logout causes null response"
159	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:159:8
158	        assert exc.response is not None, "not logged logout causes null response"
159	        assert (
160	            exc.response.code == OperationResponse.NOT_LOGGED
161	        ), "not logged logout causes non NOT LOGGER return code"
162	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:165:27
164	        correct_login = "someLogin"
165	        correct_password = "somePassword"
166	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:180:8
179	
180	        assert result is True, "Logout not succeed but it tends to be so"
181	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:191:27
190	        correct_login = "someLogin"
191	        correct_password = "somePassword"
192	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:208:8
207	        exc = exc_info.value
208	        assert (
209	            exc.response is not None
210	        ), "Exception responce object is null after incorrect login"
211	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:211:8
210	        ), "Exception responce object is null after incorrect login"
211	        assert (
212	            exc.response.code == exception_code
213	        ), "Exception code is not relevant to server answer"
214	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:217:27
216	        correct_login = "someLogin"
217	        correct_password = "somePassword"
218	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:237:8
236	
237	        assert (
238	            exc is not None
239	        ), "second attempt logout is not resulted by non-empty exeption"
240	        assert exc.response is not None, "second attempt logout causes null response"

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:240:8
239	        ), "second attempt logout is not resulted by non-empty exeption"
240	        assert exc.response is not None, "second attempt logout causes null response"
241	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationAuth.py:241:8
240	        assert exc.response is not None, "second attempt logout causes null response"
241	        assert (
242	            exc.response.code == OperationResponse.NOT_LOGGED
243	        ), "second attempt logout causes non NOT LOGGER return code"

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:19:27
18	        correct_login = "someLogin"
19	        correct_password = "somePassword"
20	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:35:8
34	
35	        assert start_balance == ret_balance, "Start balance not equal to expected one"
36	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:39:27
38	        correct_login = "someLogin"
39	        correct_password = "somePassword"
40	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:65:8
64	
65	        assert (
66	            exc.response is not None
67	        ), "Exception responce is null during incorrect getBalance"
68	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:68:8
67	        ), "Exception responce is null during incorrect getBalance"
68	        assert (
69	            exc.response.code == OperationResponse.NOT_LOGGED
70	        ), "Exception code is not relevant to server answer during incorrect getBalance"
71	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:82:27
81	        correct_login = "someLogin"
82	        correct_password = "somePassword"
83	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:105:8
104	        error_message = OperationResponse.code_to_error_message(exception_code)
105	        assert (
106	            exc.response is not None
107	        ), f"Exception responce is null during exceptio({error_message}) on getBalance"
108	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:108:8
107	        ), f"Exception responce is null during exceptio({error_message}) on getBalance"
108	        assert (
109	            exc.response.code == exception_code
110	        ), f"Exception code is not relevant to server answer during exceptio({error_message}) on getBalance"
111	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:114:27
113	        correct_login = "someLogin"
114	        correct_password = "somePassword"
115	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:130:8
129	
130	        assert (
131	            ret_balance == delta_correct_deposit
132	        ), "returned balance after correct deposit not equal to expected one"
133	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:136:27
135	        correct_login = "someLogin"
136	        correct_password = "somePassword"
137	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:156:8
155	
156	        assert (
157	            ret_balance == delta_correct_deposit
158	        ), "getBalance after correct deposit not equal to expected one"
159	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:162:27
161	        correct_login = "someLogin"
162	        correct_password = "somePassword"
163	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:189:8
188	
189	        assert (
190	            exc.response is not None
191	        ), "Exception responce is null for exception on incorrect deposit"
192	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:192:8
191	        ), "Exception responce is null for exception on incorrect deposit"
192	        assert (
193	            exc.response.code == OperationResponse.NOT_LOGGED
194	        ), "Exception code is not relevant to server answer for exception on incorrect deposit"
195	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:198:27
197	        correct_login = "someLogin"
198	        correct_password = "somePassword"
199	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:232:8
231	
232	        assert (
233	            start_balance == balance_after
234	        ), "After not logged deposit balance was changed"
235	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:246:27
245	        correct_login = "someLogin"
246	        correct_password = "somePassword"
247	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:264:8
263	        exc = excinfo.value
264	        assert (
265	            exception_code == exc.response.code
266	        ), "Exception code is not relevant to server answer"
267	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:278:27
277	        correct_login = "someLogin"
278	        correct_password = "somePassword"
279	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:306:8
305	
306	        assert (
307	            start_balance == balance_after_deposit
308	        ), "After unsucceed not logged deposit balance was changed"
309	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:312:27
311	        correct_login = "someLogin"
312	        correct_password = "somePassword"
313	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:331:8
330	
331	        assert (
332	            exception.response is not None
333	        ), "Response is null for no-money call of withdraw"
334	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:334:8
333	        ), "Response is null for no-money call of withdraw"
334	        assert (
335	            exception.response.code == OperationResponse.NO_MONEY
336	        ), "Return code is not NO MONEY for no-money call of withdraw"
337	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:337:8
336	        ), "Return code is not NO MONEY for no-money call of withdraw"
337	        assert (
338	            exception.response.body == initial_balance
339	        ), "Response body does not contain initial balance for no-money call of withdraw"
340	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:343:27
342	        correct_login = "someLogin"
343	        correct_password = "somePassword"
344	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:364:8
363	
364	        assert (
365	            actual_balance == deposit_amount - withdraw_amount
366	        ), "Incorrect balance after successful withdraw"
367	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:370:27
369	        correct_login = "someLogin"
370	        correct_password = "somePassword"
371	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:396:8
395	
396	        assert ret_balance == (
397	            delta_deposit - delta_withdraw
398	        ), "getBalance after correct withdraw not equal to expected one"
399	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:402:27
401	        correct_login = "someLogin"
402	        correct_password = "somePassword"
403	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:426:8
425	
426	        assert (
427	            exc.response is not None
428	        ), 'Exception responce is null after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
429	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:429:8
428	        ), 'Exception responce is null after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
429	        assert (
430	            exc.response.code == OperationResponse.NOT_LOGGED
431	        ), 'Exception code is not relevant to server answer after exception("+OperationResponse.codeToErrorMessage(OperationResponse.NOT_LOGGED)+") for withdraw'
432	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:435:27
434	        correct_login = "someLogin"
435	        correct_password = "somePassword"
436	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:467:8
466	
467	        assert (
468	            balance_after == start_balance
469	        ), "After not logged withdraw balance was changed"
470	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:481:27
480	        correct_login = "someLogin"
481	        correct_password = "somePassword"
482	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:500:8
499	
500	        assert (
501	            exc.response is not None
502	        ), f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
503	        assert (

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:503:8
502	        ), f"Exception response is null for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
503	        assert (
504	            exc.response.code == exception_code
505	        ), f"Exception code is not relevant to server answer for withdraw after server code({OperationResponse.code_to_error_message(exception_code)})"
506	

--------------------------------------------------
>> Issue: [B105:hardcoded_password_string] Possible hardcoded password: 'somePassword'
   Severity: Low   Confidence: Medium
   CWE: CWE-259 (https://cwe.mitre.org/data/definitions/259.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b105_hardcoded_password_string.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:517:27
516	        correct_login = "someLogin"
517	        correct_password = "somePassword"
518	        session_id = 1

--------------------------------------------------
>> Issue: [B101:assert_used] Use of assert detected. The enclosed code will be removed when compiling to optimised byte code.
   Severity: Low   Confidence: High
   CWE: CWE-703 (https://cwe.mitre.org/data/definitions/703.html)
   More Info: https://bandit.readthedocs.io/en/1.9.4/plugins/b101_assert_used.html
   Location: tests/ru/hse/client/TestServerlessClientIntegrationData.py:545:8
544	
545	        assert (
546	            balance_after_withdraw == start_balance
547	        ), "After not logged withdraw the balance was changed"

--------------------------------------------------

Code scanned:
	Total lines of code: 1330
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 193
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 33
		High: 160
Files skipped (0):

~~~~
