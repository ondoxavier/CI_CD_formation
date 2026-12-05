from pricing import calculer_prix

def test_calculer_prix():
    assert calculer_prix(100, 1.7) == 170.0
