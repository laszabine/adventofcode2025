

def read_file(filename: str) -> str: 
    line: str
    with open(filename, "r") as file: 
        line = file.readline() 
    line = line.strip()
    return line

def splitInput(line: str) -> list[int]:
    ids: list[int] = []
    intervals: list[str] = line.split(',')
    for interval in intervals: 
        begin, end = interval.split('-', 1)
        ids.extend(list(range(int(begin), int(end)+1)))
    return ids

def isValid(id: int) -> bool: 
    idAsStr = str(id)
    if len(idAsStr) % 2 == 1: 
        return True 
    else: 
        left, right  = idAsStr[ : len(idAsStr)//2 ], idAsStr[ len(idAsStr)//2 : ]
        if left == right: 
            return False 
        else: 
            return True 

def isValid2(id: int) -> bool: 
    idAsStr = str(id) 
    for sequenceLength in range(1, len(idAsStr)//2 + 1): # at least 2 repetitions 
        sequence: str = idAsStr[ : sequenceLength ]
        repetitions: int = len(idAsStr) // sequenceLength
        if sequence * repetitions == idAsStr: 
            return False 
    return True 

def main(): 
    input = read_file("puzzle02/input.txt")
    ids = splitInput(input)
    sumOfInvalidIds = sum([ 
        id 
        for id in ids 
        if not isValid2(id) 
    ])
    print(f"The sum of invalid IDs is {sumOfInvalidIds}.")

if __name__ == "__main__": 
    main() 