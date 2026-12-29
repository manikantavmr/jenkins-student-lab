from app import final_price, get_page


def test_discount():
    assert final_price(100, 10) == 90


def test_no_discount():
    assert final_price(100, 0) == 100


def test_health_page():
    assert get_page("/health") == (200, "OK")


def test_unknown_page():
    status, text = get_page("/abc")
    assert status == 404
