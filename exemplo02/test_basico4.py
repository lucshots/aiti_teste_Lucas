def somar(a,b):
    return a + b

def comprimento(lista):
    return len(lista)

def test_somar():
    assert somar(2,3) == 5
    assert somar(4,5) == 9

def test_comprimento():
    assert comprimento([1,2,3,4,5,6]) == 6
    assert comprimento([1,2,3,4,5,6,7]) == 7