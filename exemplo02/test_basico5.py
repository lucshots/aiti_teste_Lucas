from funcoes import *

def test_email_valido():
    assert email_valido("lucas.07moncao@gmail.com") is True
    assert email_valido("lucas.07moncaogmail.com") is False

def test_dividir():
    assert dividir(4,2) == 2
    assert dividir(8,0) is None