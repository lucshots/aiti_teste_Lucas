import pytest

@pytest.fixture(scope="function")
def fixtuture_function():
    return 10

@pytest.fixture(scope="module")
def fixtuture_module():
    return 20

@pytest.fixture(scope="session")
def fixtuture_session():
    return 40

def test_1(fixtuture_function):
    assert fixtuture_function == 10

def test_2(fixtuture_function, fixtuture_module):
    assert fixtuture_function == 10
    assert fixtuture_module == 20

def test_3(fixtuture_function, fixtuture_module, fixtuture_session):
    assert fixtuture_function == 10
    assert fixtuture_module == 20
    assert fixtuture_session == 40