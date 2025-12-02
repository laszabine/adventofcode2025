from puzzle02.puzzle02 import isValid, isValid2

def test_sum_part1():
    data = [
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
    expected = 1227775554

    ids = []
    invalids = []
    for begin, end, invalid in data: 
        ids.extend(list(range(begin, end+1)))
        invalids.extend(invalid)
    
    assert sum([ id for id in ids if not isValid(id) ]) == expected 


def test_sum_part2():
    data = [
        (11, 22, [11, 22]), 
        (95, 115, [99, 111]), 
        (998, 1012, [999, 1010]), 
        (1188511880, 1188511890, [1188511885]), 
        (222220, 222224, [222222]), 
        (1698522, 1698528, []), 
        (446443, 446449, [446446]), 
        (38593856, 38593862, [38593859]), 
        (565653, 565659, [565656]), 
        (824824821, 824824827, [824824824]), 
        (2121212118, 2121212124, [2121212121]),
    ]
    expected = 4174379265

    ids = []
    invalids = []
    for begin, end, invalid in data: 
        ids.extend(list(range(begin, end+1)))
        invalids.extend(invalid)
    
    assert sum([ id for id in ids if not isValid2(id) ]) == expected 

