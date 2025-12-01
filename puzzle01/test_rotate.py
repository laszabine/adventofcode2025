import pytest
from main import State, rotate 

class Test_01: 

    pytestmark = pytest.mark.parametrize(
        "input,action,result",
        [
            (State(dial=11, stoppedAtZero=0), "R8", State(dial=19, stoppedAtZero=0)),
            (State(dial=19, stoppedAtZero=0), "L19", State(dial=0, stoppedAtZero=1)),
        ]
    )

    def test_01(self, input, action, result):
        assert rotate(input, action[0], int(action[1:])) == result

class Test_02:

    pytestmark = pytest.mark.parametrize(
        "input,action,result",
        [
            (State(dial=5, stoppedAtZero=0), "L10", State(dial=95, stoppedAtZero=0)),
            (State(dial=95, stoppedAtZero=0), "R5", State(dial=0, stoppedAtZero=1))
        ]
    )

    def test_02(self, input, action, result): 
        assert rotate(input, action[0], int(action[1:])) == result 

class Test_03:

    pytestmark = pytest.mark.parametrize(
        "input,action,result",
        [
            (State(dial=50), "L68", State(dial=82)),
            (State(dial=82), "L30", State(dial=52)),
            (State(dial=52), "R48", State(dial=0, stoppedAtZero=1)),
            (State(dial=0, stoppedAtZero=1), "L5", State(dial=95, stoppedAtZero=1)),
            (State(dial=95, stoppedAtZero=1), "R60", State(dial=55, stoppedAtZero=1)),
            (State(dial=55, stoppedAtZero=1), "L55", State(dial=0, stoppedAtZero=2)),
            (State(dial=0, stoppedAtZero=2), "L1", State(dial=99, stoppedAtZero=2)),
            (State(dial=99, stoppedAtZero=2), "L99", State(dial=0, stoppedAtZero=3)),
            (State(dial=0, stoppedAtZero=3), "R14", State(dial=14, stoppedAtZero=3)),
            (State(dial=14, stoppedAtZero=3), "L82", State(dial=32, stoppedAtZero=3))
        ]
    )

    def test_03(self, input, action, result):
        assert rotate(input, action[0], int(action[1:])) == result
