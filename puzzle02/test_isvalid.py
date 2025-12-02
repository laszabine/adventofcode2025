import pytest 

from puzzle02.puzzle02 import isValid 

@pytest.mark.parametrize(
    "begin, end, expected", 
    [
        (11, 22, [11,22]), 
        (95, 115, [99]), 
        (998, 1012, [1010]), 
        (1188511880, 1188511890, [1188511885]), 
        (222220, 222224, [222222]), 
        (1698522, 1698528, []), 
        (446443, 446449, [446446]), 
        (38593856, 38593862, [38593859]), 
        (565653, 565659, []), 
        (824824821, 824824827, []), 
        (2121212118, 2121212124, []),
    ]
)
def test_01(begin, end, expected):
    ids = range(begin, end+1)
    assert [ id for id in ids if not isValid(id) ] == expected
