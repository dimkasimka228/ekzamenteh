from main import calculate_scholarship
#сер бал 80
def test_basic():
    assert calculate_scholarship(80, 100, 1000) == 300
#нульовий бал
def test_zero_grade():
    assert calculate_scholarship(0, 100, 1000) == 0
#макс бал
def test_full_grade():
    assert calculate_scholarship(100, 100, 1000) == 1000
