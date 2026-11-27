from covert_rup import currency

def test_currency():
    assert currency(980) == 10

def test_usd_to_inr():
    assert currency(10) == 980