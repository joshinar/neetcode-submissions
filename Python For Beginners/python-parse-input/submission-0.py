from typing import List

def read_integers() -> List[int]:
    stri = input().split(",")
    res=[]
    for s in stri:
        res.append(int(s))
    return res


# do not modify the code below
print(read_integers())
print(read_integers())
print(read_integers())
