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
    passedZero = state.passedZero

    # BEGIN ROMAN ###
    fullCycles = clicks // 100
    passedZero = passedZero + fullCycles
    clicks = clicks % 100

    # END ROMAN ####

    if direction == "R": 
        dial += clicks 
    elif direction == "L": 
        dial -= clicks 

    stoppedAtZero = state.stoppedAtZero 
    if dial % 100 == 0:
        stoppedAtZero += 1
    
    # case 1: stops at 0
    # case 2: clicks > 100
    # case 3: clicks < 100 and passes 0

    if (dial <= 0 or 100 <= dial):
        passedZero += 1 
        dial = dial % 100

    if dial == 0 or state.dial == 0:
    # if dial == 0:
    # case 1: stops at 0 
        if fullCycles > 0 or passedZero > 0: 
            passedZero -= 1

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
    