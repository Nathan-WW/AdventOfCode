import time

def ReadInput_List(filepath: str, type: str = "int", split: str = "\n"):
    # Open file and set up variables
    f = open(filepath)

    array = []

    # Turn each newline into an array element
    if type == "int":
        for l in f:
            array.append(int(l.split(split)[0]))
    elif type == "matrix":
        for l in f:
            if split == "":
                array.append(list(l.split("\n")[0]))
            else:
                array.append(str(l.split(split)[0]))
    elif type == "str":
        for l in f:
            if split == "":
                array.append(list(l))
                return array[0]
            else:
                array.append(str(l.split(split)[0]))
    return array

def ExectutionTime(state: str):
    if state == "start":
        global start_time
        start_time =time.perf_counter()
    if state == "end":
        end_time = time.perf_counter()
        runtime = end_time - start_time

        print(f"Runtime: {runtime:.8f} seconds")