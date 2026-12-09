from Common import Input

Input.ExectutionTime("start")

def BackwardSeed(seed: str, position: int):
    # Work out which step of the seed the postition was extended on
    org_size = len(seed)
    size = org_size
    n = 0
    while size < position:
        n += 1
        size += n

    # The part of the copy this letter was
    new_position = n + (size-position)

    # Now go backwards to work out what the letter was
    if new_position > org_size:
        letter_position = BackwardSeed(seed, new_position)
    else:
        return seed[new_position-1]

    return letter_position

#########################################
#              PARAMATERS               #
#########################################
seed = "snfmqphd"
PASS_START = 100000000001679
PASS_LENGTH = 16
password = ''

for i in range(PASS_START, PASS_START + PASS_LENGTH):
    password += BackwardSeed(seed, i)
    
print(f"The password is {password}")

Input.ExectutionTime("end")