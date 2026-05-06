import pytest
from part1 import calculate_interest

@pytest.mark.parametrize("deposit, expected", [
    (0, "0.00"), #less than tier 1
    (1000, "30.00"), #tier 1 Boundary
    (11000, "380.00"), #tier 2 Boundary
    (100000, "3940.00"), #tier 3 Boundary
    (110000, "111111.00"),#tier 4 calculation
])

#testing bounddaries
def test_interest_calculations(deposit, expected):
    assert calculate_interest(deposit) == expected    

#non positive numbers
@pytest.mark.parametrize("invalid_input", [
    (-1), #Negative number
    ("100"), #string
    (True) #boolean
])

def test_invalid_inputs(invalid_input):
    with pytest.raises(ValueError):
        calculate_interest(invalid_input)