"""Arithmetic reference for the listed lab vectors only. Run with python3 check.py."""

def booth(q, m):
    previous = acc = 0
    q &= 0xffffffff
    for _ in range(32):
        bit = q & 1
        acc += (previous - bit) * m
        previous = bit
        q = (q >> 1) | ((acc & 1) << 31)
        acc >>= 1
    return (acc << 32) | q


for q, m in [(0xffff00, 0x10000001), (0xf0f0f0f, 0x6060606), (6,-7), (-6,7), (-6,-7)]:
    result = booth(q, m)
    print(f'{q} x {m} = {result & ((1<<64)-1):016X}')
    assert result == q * m
