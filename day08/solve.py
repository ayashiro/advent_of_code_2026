import sys
def checkIndex(ind:int, seed:int):
    assert ind >= 0
    left = 0
    right = ind
    while right - left > 1:
        mid = (right + left) // 2
        dm = seed + ((mid-1) * mid ) // 2
        if  dm <= ind:
            left = mid
        else:
            right = mid
    return left

def chInd(ind:int, seed: int):
    bucket = checkIndex(ind, len(seed))
    if bucket == 0:
        return seed[ind]
    indInBucket = ind - (len(seed) + (bucket * (bucket - 1))//2)
    tmp = bucket - indInBucket + bucket - 2
    return chInd(tmp, seed)

with open(sys.argv[1]) as f:
    lines = [line.strip() for line in f.readlines()]
    l1, l2 , l3 = lines[:3]
    seed = l1.split()[1]
    st = int(l2.split()[2]) - 1
    length = int(l3.split()[2])
    print("".join(chInd(i, seed) for i in range(st, st + length)))
    st += 100000000000000
    print("".join(chInd(i, seed) for i in range(st, st + length)))
