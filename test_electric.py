from electric import ElectricProduct

def test_total_cost_normal():
    product = ElectricProduct("Electric Fan", "EF101", 2500, 2)
    assert product.total_cost() == 5000

def test_total_cost_zero_quantity():
    product = ElectricProduct("LED Bulb", "LB201", 150, 0)
    assert product.total_cost() == 0

def test_total_cost_single_item():
    product = ElectricProduct("Heater", "HT301", 3000, 1)
    assert product.total_cost() == 3000
