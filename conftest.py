import pytest

@pytest.fixture()
def setup_and_teardown():
    print("Launch browser")
    print("Open app URL")
    yield
    print("Logout from app")
    print("Close browser")