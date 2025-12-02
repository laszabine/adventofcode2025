import pytest
from puzzle01.puzzle01 import State, rotate, read_file

class DummyTest: 
    def test(self, input, action, result): 
        prediction = rotate(input, action[0], int(action[1:]))
        assert prediction.dial == result.dial 
        assert prediction.stoppedAtZero == result.stoppedAtZero 
        assert prediction.passedZero == result.passedZero


class Test_Part1_Examples1(DummyTest): 

    pytestmark = pytest.mark.parametrize(
        "input,action,result",
        [
            (State(dial=11, stoppedAtZero=0), "R8", State(dial=19, stoppedAtZero=0)),
            (State(dial=19, stoppedAtZero=0), "L19", State(dial=0, stoppedAtZero=1)),
        ], 
        ids = [
            "11_R8_19",
            "19_L19_0",
        ]
    )

class Test_Part1_Examples2(DummyTest):

    pytestmark = pytest.mark.parametrize(
        "input,action,result",
        [
            (State(dial=5, stoppedAtZero=0), "L10", State(dial=95, stoppedAtZero=0, passedZero=1)),
            (State(dial=95, stoppedAtZero=0), "R5", State(dial=0, stoppedAtZero=1))
        ],
        ids = [
            "from_right_go_left_past_zero",
            "from_left_go_to_zero",
        ]
    )

class Test_Part1_Examples3(DummyTest):

    pytestmark = pytest.mark.parametrize(
        "input, action, result",
        [
            (State(50, 0, 0), "L68", State(82, 0, 1)),
            (State(82, 0, 1), "L30", State(52, 0, 1)),
            (State(52, 0, 1), "R48", State( 0, 1, 1)),
            (State( 0, 1, 1), "L5" , State(95, 1, 1)),
            (State(95, 1, 1), "R60", State(55, 1, 2)),
            (State(55, 1, 2), "L55", State( 0, 2, 2)),
            (State( 0, 2, 2), "L1" , State(99, 2, 2)),
            (State(99, 2, 2), "L99", State( 0, 3, 2)),
            (State( 0, 3, 2), "R14", State(14, 3, 2)),
            (State(14, 3, 2), "L82", State(32, 3, 3)),
        ],
        ids = [
            "50_L68_82", 
            "82_L30_52", 
            "52_R48_0",
            "0_L5_95",
            "95_L60_55",
            "55_L55_0",
            "0_L1_99",
            "99_L99_0",
            "0_R14_14",
            "14_L82_32",
        ]
    )

def test_part1():
    actions = read_file("puzzle01/input.txt")
    state = State(dial=50)
    for action in actions: 
        state = rotate(state, action[0], int(action[1:]))
    assert state.stoppedAtZero == 1180

class Test_Part2_Examples1(Test_Part1_Examples3):
    pass 

def test_Part2_Examples2():
    assert rotate(State(50), "R", 1000) == State(dial=50, passedZero=10)

class Test_Part2_PassedZero_R(DummyTest): 
    
    pytestmark = pytest.mark.parametrize(
        "input, action, result",
        [
            (State(1),  "R1",   State(2)),
            (State(1),  "R101", State(dial=2, passedZero=1)),
            (State(0),  "R2",   State(2)),
            (State(0),  "R102", State(dial=2, passedZero=1)),
            (State(99), "R1",   State(dial=0, stoppedAtZero=1)),
            (State(99), "R101", State(dial=0, stoppedAtZero=1, passedZero=1)),
            (State(98), "R3", State(dial=1, passedZero=1)),
            (State(98), "R103", State(dial=1, passedZero=2)),
            (State(0), "R100", State(dial=0, stoppedAtZero=1, passedZero=0)),
            (State(0), "R200", State(dial=0, stoppedAtZero=1, passedZero=1)),
        ], 
        ids = [
            "from_right_go_right",
            "from_right_go_one_full_cycle_then_right",
            "from_zero_to_right",
            "from_zero_go_one_full_circle_then_right",
            "99_R1_0",
            "99_R101_0",
            "from_left_to_past_zero",
            "from_left_go_one_full_cycle_past_zero",
            "from_zero_go_one_full_cycle_back_to_zero",
            "from_zero_go_two_full_cycles_back_to_zero",
        ]
    )

class Test_Part2_PassedZero_L(DummyTest):

    pytestmark = pytest.mark.parametrize(
        "input, action, result",
        [
            (State(3), "L1", State(2)),
            (State(3), "L4", State(dial=99, passedZero=1)),
            (State(3), "L104", State(dial=99, passedZero=2)),
            (State(0), "L1", State(dial=99)), 
            (State(0), "L101", State(dial=99, passedZero=1)),
            (State(99), "L1", State(dial=98)),
            (State(99), "L101", State(dial=98, passedZero=1)),
            (State(3), "L3", State(dial=0, stoppedAtZero=1)),
            (State(3), "L103", State(dial=0, stoppedAtZero=1, passedZero=1)),
            (State(0), "L100", State(dial=0, stoppedAtZero=1, passedZero=0)),
            (State(0), "L200", State(dial=0, stoppedAtZero=1, passedZero=1))
        ],
        ids = [
            "3_L1_2",
            "3_L4_99",
            "3_L104_99",
            "0_L1_99",
            "0_L101_99",
            "99_L1_98",
            "99_L101_98",
            "3_L3_0",
            "3_L103_0", 
            "0_L100_0",
            "0_L200_0",
        ]
    )
