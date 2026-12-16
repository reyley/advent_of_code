from collections import Counter

from utils.utils import *


def main(example=False):
    c = Counter()
    for line in read_file(example):
        num = int(line)
        c.update([num])
    min_3 = c.most_common(3)
    max_i = 0
    for x, num_x in c.items():
        new_max = False
        if num_x < min_3[max_i][1]:
            min_3[max_i] = (x, num_x)
            new_max = True
        if new_max:
            max_i = 0
            max_count = 0
            for i, tup in enumerate(min_3):
                y, num_y = tup
                if num_y > max_count:
                    max_i = i
                    max_count = num_y

    res = mul([x[0] for x in min_3])
    print(res)
    return res


assert main(True) == 193050
main()