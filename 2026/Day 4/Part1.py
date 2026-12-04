from Common import Input
Input.ExectutionTime("start")

def CheckInstruction(code: str, instruction: str):
    i_n = 0
    for c in code:
        if c != "?" and c != instruction[i_n]:
            return False
        i_n += 1
        if i_n > len(instruction)-1:
            i_n = 0
    return True

def FindRequirements(code: str):
    requirements = {}

    for c in range(len(code)):
        if code[c] != "?":
            if code[c] in requirements:
                requirements[code[c]].append(c)
            else:
                requirements[code[c]] = [c]

    return requirements

def HasDuplicateOrNone(d):
    return len(set(d.values())) < len(d) or None in d.values()

def ArrayDupplicates(arr):
  return len(arr) != len(set(arr))

def FindInstructionLength(code: str, requirements: dict):
    code_length = len(code)
    bad = False

    for ins_length in range(1, code_length+1):
        modulus = {k: None for k in requirements.keys()}
        for letter, postions in requirements.items():
            modulu_arr = []
            for pos in postions:
                modulu = pos % ins_length
                modulu_arr.append(modulu)
                if ArrayDupplicates(modulu_arr):
                    bad = True
                    break
                modulus[letter] = max(modulu_arr)
            if bad:
                bad = False
                break
            if not HasDuplicateOrNone(modulus):
                test_ins = '.' * ins_length
                for tl, tp in modulus.items():
                    test_ins = test_ins[:tp] + tl + test_ins[tp + 1:]
                if CheckInstruction(code, test_ins):
                    return ins_length, test_ins
    
    return code_length, "FULL"
        
            
codes = Input.ReadInput_List("Day 4/TestInput.txt", "str")
letters = ["r", "o", "y", "g", "b", "v"]

total = 0

for code in codes:
    if set(code) == {"?"}:
        total += 1
        print(f"code: {code},\t\t\tlength: 1, instruction: .")
    else:
        req = FindRequirements(code)
        temp_total, temp_code = FindInstructionLength(code, req)
        print(f"code: {code},\t\t\tlength: {temp_total}, instruction: {temp_code}")
        total += temp_total

print(total)

Input.ExectutionTime("end")