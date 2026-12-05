from Common import Input
Input.ExectutionTime("start")

def FindRequirements(code: str):
    requirements = {}

    for c in range(len(code)):
        if code[c] != "?":
            if code[c] in requirements:
                requirements[code[c]].append(c)
            else:
                requirements[code[c]] = [c]

    return requirements

def ArrayDupplicates(arr):
  return len(arr) != len(set(arr))

def PrintHelp(code: str, modulus: dict, ins_length: int):
    ins = "." * ins_length

    for l, m in modulus.items():
        for v in m:
            ins = ins[:v] + l + ins[v+1:]

    print(f"Code: {code}\t\t Instruction Length: {ins_length}\t\t Instruction: {ins}")

def FindInstructionLength(code: str, requirements: dict):
    code_length = len(code)

    for ins_length in range(1, code_length+1):
        modulus = {k: set([x % ins_length for x in v]) for k, v in requirements.items()}
        combined = []
        for m in modulus.values():
            combined.extend(m)
        
        if not ArrayDupplicates(combined):
            PrintHelp(code, modulus, ins_length)
            return ins_length
        
        
            
codes = Input.ReadInput_List("Day4/Input.txt", "str")

total = 0

for code in codes:
    if set(code) == {"?"}:
        total += 1
    else:
        req = FindRequirements(code)
        total += FindInstructionLength(code, req)

print(total)

Input.ExectutionTime("end")