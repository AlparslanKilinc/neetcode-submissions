from typing import List

def read_integers() -> List[int]:
    read_std = input("")
    return [int(x) for x in read_std.split(",")]

# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
