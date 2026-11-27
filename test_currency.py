
from currency import currency, usd_to_inr

def test_currency():
    assert currency(980) == 10

def test_currency2():
    assert currency(1960) == 20

def test_currency3():
    assert currency(490) == 5

def test_usd_to_inr():
    assert usd_to_inr(10) == 980

def test_usd_to_inr2():
    assert usd_to_inr(20) == 1960

def test_usd_to_inr3():
    assert usd_to_inr(5) == 490
