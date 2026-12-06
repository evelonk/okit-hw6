import os
import shutil
import socket
import time
from pathlib import Path
from subprocess import PIPE, Popen, TimeoutExpired
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client


def _wait_for_server(process: Popen, log_path: Path, timeout_s: float = 12.0) -> None:
    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline and process.poll() is None:
        if "Enter stop to stop a server:" in log_path.read_text(encoding="utf-8"):
            return
        time.sleep(0.1)
    pytest.fail(f"Java server failed to start:\n{log_path.read_text(encoding='utf-8')}")


@pytest.fixture(scope="module")
def server_url(tmp_path_factory: pytest.TempPathFactory):
    provided_url = os.getenv("SERVER_URL")
    if provided_url:
        yield provided_url
        return

    java = shutil.which("java")
    if java is None:
        pytest.fail("Java 17 is required to run the bundled server")
    project_root = Path(__file__).resolve().parents[4]
    jars = project_root / "server"
    run_dir = tmp_path_factory.mktemp("bank-server")
    jar_path = jars / "HomeTask04Java.jar"
    log_path = run_dir / "server.log"

    with socket.socket() as listener:
        listener.bind(("127.0.0.1", 0))
        port = listener.getsockname()[1]

    with log_path.open("w") as log, Popen(
        [java, "-jar", str(jar_path), str(port)],
        cwd=run_dir,
        stdin=PIPE,
        stdout=log,
        stderr=log,
        text=True,
    ) as process:
        try:
            _wait_for_server(process, log_path)
            yield f"http://127.0.0.1:{port}"
        finally:
            _stop_server(process)


def _stop_server(process: Popen) -> None:
    if process.poll() is not None:
        return
    try:
        process.communicate("stop\n", timeout=5)
    except TimeoutExpired:
        process.terminate()
        try:
            process.wait(timeout=3)
        except TimeoutExpired:
            process.kill()
            process.wait()


class TestServerClientSystem:
    def test_client_register_success(self, server_url):
        client = Client(server_url, None)
        account = client.register(f"register_{uuid4().hex}", "somePassword")
        assert account is not None
        assert account.active_session is not None
        assert client.logout(account)

    def test_client_login_success(self, server_url):
        client = Client(server_url, None)
        login = f"relogin_{uuid4().hex}"
        account = client.register(login, "somePassword")
        assert account is not None
        assert client.logout(account)

        account = client.login(login, "somePassword")
        assert account is not None
        assert account.active_session is not None
        assert client.logout(account)

    def test_balance_operations(self, server_url):
        client = Client(server_url, None)
        account = client.register(f"balance_{uuid4().hex}", "somePassword")
        assert account is not None
        try:
            assert client.get_balance(account) == 0.0
            assert client.deposit(account, 25.5) == 25.5
            assert client.withdraw(account, 10.25) == 15.25
            assert client.get_balance(account) == 15.25
        finally:
            client.logout(account)
