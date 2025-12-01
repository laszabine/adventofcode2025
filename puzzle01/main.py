from dataclasses import dataclass

@dataclass 
class State:
    dial: int
    stoppedAtZero: int = 0

def rotate(state: State, direction, clicks: int): 
    dial = state.dial 

    if direction == "R": 
        dial += clicks 
    elif direction == "L": 
        dial -= clicks 
    dial = dial % 100

    stoppedAtZero = state.stoppedAtZero 
    if dial == 0: 
        stoppedAtZero += 1

    newstate = State(dial, stoppedAtZero)
    return newstate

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
    print(f"The dial has pointed to 0 a total of {endState.stoppedAtZero} times.")
    