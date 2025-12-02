from dataclasses import dataclass, field

@dataclass 
class State:
    dial: int
    stoppedAtZero: int = 0
    passedZero: int = 0
    touchedZero: int = field(compare=False, default=0)

    def __post_init__(self):
        self.touchedZero = self.stoppedAtZero + self.passedZero


def rotate(state: State, direction: str, clicks: int): 
    dial = state.dial 
    stoppedAtZero = state.stoppedAtZero 
    passedZero = state.passedZero

    # if clicks > 100, reduce down to clicks < 100 
    fullCycles = clicks // 100
    passedZero += fullCycles
    clicks = clicks % 100

    # now turn the wheel 
    if direction == "R": 
        dial += clicks 
    elif direction == "L": 
        dial -= clicks 

    # case 0: we went from 0 by n*100 clicks 
    if state.dial == 0 and dial % 100 == 0: 
        stoppedAtZero += 1
        dial = dial % 100
        if fullCycles > 0: 
            passedZero -= 1

    # case 1: start at 0
        # we know we won't pass zero anymore 
    elif state.dial == 0: 
        # if we went L we need to 
        dial = dial % 100 

    # case 2: stop at 0
        # we know we didn't pass zero 
    elif dial % 100 == 0:
        stoppedAtZero += 1
        dial = dial % 100 # if we went R

    # case 3: pass 0 
        # we didn't start at 0 and won't stop at 0
    elif (dial < 0 or 100 < dial):
        passedZero += 1 
        dial = dial % 100

    # case 4: neither 
    else: 
        pass 

    newState = State(dial=dial, 
                     stoppedAtZero=stoppedAtZero, 
                     passedZero=passedZero,
                    )
    return newState

def read_file(filename: str): 
    actions = []
    with open(filename, "r") as file: 
        lines = file.readlines() 
    for line in lines: 
        action = line.strip()
        actions.append(action)
    return actions 

def main(): 
    actions = read_file("puzzle01/input.txt")
    state = State(dial=50)
    for action in actions: 
        state = rotate(state, action[0], int(action[1:]))
    return state 

if __name__ == "__main__":    
    endState: State = main()
    print(endState)
    print(f"The dial has stopped at 0 a total of {endState.stoppedAtZero} times.")
    print(f"The dial has stopped at or passed over 0 a total of {endState.stoppedAtZero + endState.passedZero} times.")
    