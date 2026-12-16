from collections import Counter

from utils.utils import *


def main(example=False):
    c = Counter()
    for line in read_file(example):
        num = int(line)
        c.update([num])
    max_3 = [x[0] for x in c.most_common(3)]
    res = mul(max_3)
    print(res)
    return res


assert main(True) == 186276
main()