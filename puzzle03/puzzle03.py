
def read_file(filename: str): 
    banks = []
    with open(filename, "r") as file: 
        lines = file.readlines() 
    for line in lines: 
        bank = line.strip()
        banks.append(bank)
    return banks 

def turnOnTwoBatteries(bank: str) -> int: 
    batteries = list(bank)
    batteries = list(map(int, batteries))
    
    # für die linke Batterie nehm ich die linkeste occurrence mit dem maximalen Wert
    leftJoltage = max(batteries[:-1]) # maximal ignoriert die allerletzte Battery
    leftIndex = batteries.index(leftJoltage) # linkeste occurrence 

    # für die rechte Batterie nehm ich den maximalen Wert rechts von leftIndex 
    rightJoltage = max(batteries[leftIndex+1 :])

    return leftJoltage * 10 + rightJoltage

def turnOnTwelveBatteries(bank: str) -> int: 
    batteries = list(map(int, list(bank)))

    joltage: list[int] = [None] * 13
    index: list[int] = [None] * 13

    joltage[0] = 0
    index[0] = -1
    for i in range(1, 13): # i=1 to i=12 
        startMaxSearchFromLeft = index[i-1] + 1
        stopMaxSearchFromRight = 12-i

        if i < 12: 
            batteriesToSearch = batteries[ startMaxSearchFromLeft : -stopMaxSearchFromRight ]
        else: 
            batteriesToSearch = batteries[ startMaxSearchFromLeft : ]
            # because mylist[x : -0] will yield []
        
        joltage[i] = max(batteriesToSearch)
        index[i] = batteries.index(joltage[i], startMaxSearchFromLeft)
    
    joltageStr = list(map(str, joltage))
    return int(''.join(joltageStr))

def main(): 
    banks = read_file("puzzle03/input.txt")
    joltages = list(map(turnOnTwelveBatteries, banks))
    total_joltage = sum(joltages)
    print(f"The total output joltage is {total_joltage}.")

if __name__ == "__main__":
    main()