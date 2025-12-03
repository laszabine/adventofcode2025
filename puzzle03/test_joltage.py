import pytest

from puzzle03.puzzle03 import turnOnTwoBatteries, turnOnTwelveBatteries

@pytest.mark.parametrize(
        "bank, max", 
        [
            ("987654321111111", 98), 
            ("811111111111119", 89), 
            ("234234234234278", 78), 
            ("818181911112111", 92),
        ]
)
def test_01(bank, max):
    assert turnOnTwoBatteries(bank) == max

@pytest.mark.parametrize(
        "bank, max", 
        [
            ("987654321111111", 987654321111), 
            ("811111111111119", 811111111119), 
            ("234234234234278", 434234234278), 
            ("818181911112111", 888911112111),
        ]
)
def test_02(bank, max): 
    assert turnOnTwelveBatteries(bank) == max