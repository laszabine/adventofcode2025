import pytest

from puzzle02.puzzle02 import splitInput

def test_01():
    input = "11-22,95-115"
    expected = list(range(11,22)) + list(range(95,115))
    # ",998-1012,1188511880-1188511890,222220-222224,1698522-1698528,446443-446449,38593856-38593862,565653-565659,824824821-824824827,2121212118-2121212124"

    given = splitInput(input)

    assert given == expected 