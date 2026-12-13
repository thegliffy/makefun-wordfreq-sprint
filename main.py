import os
import sys
from collections import Counter

# Translate table: fold A-Z to a-z, keep a-z, map every other byte to space.
_tbl = bytearray([32] * 256)
for _b in range(97, 123):
    _tbl[_b] = _b
for _b in range(65, 91):
    _tbl[_b] = _b + 32
_TBL = bytes(_tbl)


def main():
    with open(sys.argv[1], 'rb') as f:
        data = f.read()
    counts = Counter(data.translate(_TBL).split())
    items = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:100]
    with open(sys.argv[2], 'wb') as f:
        f.write(b''.join(w + b' ' + str(c).encode() + b'\n' for w, c in items))


if __name__ == '__main__':
    main()
