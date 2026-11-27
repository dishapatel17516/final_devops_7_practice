from currency import currency, usd_to_inr

def test_inr_to_usd():
    assert currency(980) == 10

def test_usd_to_inr():
    assert usd_to_inr(10) == 980