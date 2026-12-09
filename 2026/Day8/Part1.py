from Common import Input

Input.ExectutionTime("start")

def ExtendSeed(seed: str, n: int):
    return seed + seed[n-1:n-1+n][::-1]

#########################################
#              PARAMATERS               #
#########################################
seed = "snfmqphd"
PASS_START = 1679
PASS_LENGTH = 16
n = 0

while len(seed) < PASS_START + PASS_LENGTH:
    n += 1
    seed = ExtendSeed(seed, n)
    
print(f"The password is {seed[PASS_START-1:PASS_START-1+PASS_LENGTH]}")


Input.ExectutionTime("end")